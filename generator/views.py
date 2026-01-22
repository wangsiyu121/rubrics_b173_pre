import json
import os
import requests
from django.shortcuts import render
import random
from django.http import JsonResponse
from .constants import ENTITY_PROPERTY_TRIPLES, CATEGORY_SUBCATEGORY_TRIPLES, SUBCATEGORY_ENTITY_TRIPLES, TITLE_TEMPLATES_BY_SLOTS

def get_entity_properties(entity_property_triples):
    """
    Stores a list of (property_value, predicate) tuples for each entity.
    """
    property_dict = {}
    for entity, predicate, prop_value in entity_property_triples:
        if entity not in property_dict:
            property_dict[entity] = []
        property_dict[entity].append((prop_value, predicate))
    return property_dict

def get_categories_and_subcategories(category_subcategory_triples, subcategory_entity_triples):
    """
    Constructs a dictionary similar to the old CATEGORIES_WITH_ENTITIES
    from the new triple structures for display purposes and entity lookup.
    """
    categories_with_entities = {}

    # Populate main categories and subcategories
    for subcategory, predicate, main_category in category_subcategory_triples:
        if main_category not in categories_with_entities:
            categories_with_entities[main_category] = {}
        categories_with_entities[main_category][subcategory] = [] # Initialize with empty list for entities

    # Populate entities into their respective subcategories
    for entity, predicate, subcategory in subcategory_entity_triples:
        for main_category, subcategories_dict in categories_with_entities.items():
            if subcategory in subcategories_dict:
                subcategories_dict[subcategory].append(entity)
                break # Entity found its subcategory, move to next entity

    return categories_with_entities

def local_generate_title(selected_main_categories, selected_subcategories_dict=None, num_slots=1):
    """
    Generates a title locally based on selected main categories and optional subcategories.
    Entities are randomly picked from the selected (sub)categories, with filtering based on template slot requirements
    (property value and predicate).
    """

    entity_pool = []
    
    # Get the structured categories and subcategories from the triples
    categories_with_entities = get_categories_and_subcategories(CATEGORY_SUBCATEGORY_TRIPLES, SUBCATEGORY_ENTITY_TRIPLES)


    for main_cat in selected_main_categories:
        if main_cat in categories_with_entities:
            if selected_subcategories_dict and main_cat in selected_subcategories_dict:
                for sub_cat in selected_subcategories_dict[main_cat]:
                    if sub_cat in categories_with_entities[main_cat]:
                        entity_pool.extend(categories_with_entities[main_cat][sub_cat])
            else:
                for sub_cat_entities in categories_with_entities[main_cat].values():
                    entity_pool.extend(sub_cat_entities)

    entity_properties_with_predicates = get_entity_properties(ENTITY_PROPERTY_TRIPLES)

    entity_pool = list(dict.fromkeys(entity_pool))

    if not entity_pool:
        return "No entities found for the selected categories/subcategories. Please select more options."

    if num_slots < 1:
        return "Please select at least 1 slot."
    elif num_slots > 3:
        return "Please select no more than 3 slots."

    try:
        template_options = TITLE_TEMPLATES_BY_SLOTS.get(str(num_slots), [])
        if not template_options:
            return f"No templates available for {num_slots} slots."

        template, slot_requirements = random.choice(template_options)

        chosen_entities = []
        for slot_index, required_predicate_props in enumerate(slot_requirements):
            filtered_pool = []
            if required_predicate_props:
                for entity in entity_pool:
                    entity_pred_props = entity_properties_with_predicates.get(entity, [])
                    if any(req_pp in entity_pred_props for req_pp in required_predicate_props):
                        filtered_pool.append(entity)
                if not filtered_pool:
                    return f"No entities match required properties/predicates for slot {slot_index + 1} in template. Try different categories."
            else:
                filtered_pool = entity_pool

            if not filtered_pool:
                return f"Not enough entities for slot {slot_index + 1} even after filtering. Consider broadening categories or templates."

            selected_entity = random.choice(filtered_pool)
            chosen_entities.append(selected_entity)
            entity_pool = [e for e in entity_pool if e != selected_entity]

        format_args = {f"entity_{i+1}": entity for i, entity in enumerate(chosen_entities)}
        return template.format(**format_args)

    except ValueError as e:
        return f"Not enough unique entities to generate a title for {num_slots} slots. Try selecting more categories/subcategories. Error: {e}"
    except IndexError:
        return "An error occurred during entity selection. Please check your category/subcategory data."
    except KeyError as e:
        return f"Template error: Not enough entities selected to fill all slots. Missing entity: {e}. Try different categories or templates."
    
# Function to call Lambda API for title generation (unchanged)
def call_lambda_api(categories, subcategories=None, num_titles=1):
    lambda_endpoint = "your-lambda-endpoint-url"

    # Prepare subcategory information if available
    category_data = []
    for cat in categories:
        cat_info = {"main": cat}
        if subcategories and cat in subcategories and subcategories[cat]:
            cat_info["sub"] = subcategories[cat]
        category_data.append(cat_info)

    payload = {
        "categories": category_data,
        "num_titles": num_titles,
        "prompt": f"Generate {num_titles} YouTube title(s) for: {', '.join(categories)}"
    }

    try:
        response = requests.post(lambda_endpoint, json=payload)
        response.raise_for_status()
        return response.json().get('titles', []), None
    except requests.exceptions.RequestException as e:
        return None, f"Error connecting to Lambda: {e}"

def generate_youtube_title(request):
    generated_titles = []
    selected_main_categories = []
    selected_subcategories_from_form = {}
    error_message = None
    num_titles = 1
    num_slots = 1

    # Get categories and subcategories from triples for display
    categories_with_entities = get_categories_and_subcategories(CATEGORY_SUBCATEGORY_TRIPLES, SUBCATEGORY_ENTITY_TRIPLES)
    main_categories_for_display = list(categories_with_entities.keys())

    if request.method == 'POST':
        selected_main_categories = request.POST.getlist('main_categories')
        num_titles = int(request.POST.get('num_titles', 1))
        num_slots = int(request.POST.get('num_slots', 1))

        for main_cat in selected_main_categories:
            selected_sub_list = request.POST.getlist(f'subcategories_{main_cat}', [])
            if selected_sub_list:
                selected_subcategories_from_form[main_cat] = selected_sub_list

        for _ in range(num_titles):
            title = local_generate_title(selected_main_categories, selected_subcategories_from_form, num_slots)
            generated_titles.append(title)

    context = {
        'main_categories': main_categories_for_display,
        'categories_with_entities': categories_with_entities, # Pass this for template rendering
        'generated_titles': generated_titles,
        'selected_main_categories': selected_main_categories,
        'selected_subcategories': selected_subcategories_from_form,
        'error_message': error_message,
        'num_titles': num_titles,
        'num_slots': num_slots, # Ensure num_slots is passed to the context
    }

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'generated_titles': generated_titles,
            'selected_main_categories': selected_main_categories,
            'selected_subcategories': selected_subcategories_from_form,
            'error_message': error_message,
        })
    else:
        return render(request, 'title_generator.html', context)