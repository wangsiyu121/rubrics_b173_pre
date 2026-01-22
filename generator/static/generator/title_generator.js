// Constants for maximum allowed categories and subcategories
const maxMainCategories = 3;
const maxTotalSubcategories = 3;
let selectedMainCategories = new Set();

// Initialize the script when the DOM is fully loaded
document.addEventListener('DOMContentLoaded', function() {
    // Restore previously selected main categories from checked checkboxes
    document.querySelectorAll('input[name="main_categories"]:checked').forEach(checkbox => {
        selectedMainCategories.add(checkbox.value);
    });
    // Update the states of categories and subcategories
    updateCategoryStates();
    updateSubcategoryStates();
});

// Event listeners for main category selection
document.querySelectorAll('.category-option').forEach(option => {
    option.addEventListener('click', function(event) {
        // Prevent selection if the category is disabled and not already checked
        if (this.classList.contains('disabled') && !this.querySelector('input[type="checkbox"]').checked) {
            event.preventDefault();
            return;
        }

        // Toggle the checkbox state
        const checkbox = this.querySelector('input[type="checkbox"]');
        const mainCategoryName = this.dataset.category;
        const subcategoryDiv = document.getElementById(`subcategories_for_${mainCategoryName}`);
        
        checkbox.checked = !checkbox.checked;

        if (checkbox.checked) {
            // Add category if under the maximum limit
            if (selectedMainCategories.size < maxMainCategories) {
                selectedMainCategories.add(mainCategoryName);
                this.classList.add('selected');
                if (subcategoryDiv) subcategoryDiv.style.display = 'block';
            } else {
                checkbox.checked = false;
            }
        } else {
            // Remove category and hide subcategories
            selectedMainCategories.delete(mainCategoryName);
            this.classList.remove('selected');
            if (subcategoryDiv) {
                subcategoryDiv.style.display = 'none';
                // Uncheck all subcategory checkboxes
                subcategoryDiv.querySelectorAll('input[type="checkbox"]').forEach(subCheckbox => {
                    subCheckbox.checked = false;
                    subCheckbox.closest('.subcategory-label').classList.remove('selected');
                });
            }
        }
        // Update states after selection change
        updateCategoryStates();
        updateSubcategoryStates();
    });
});

// Function to update the enabled/disabled state of main categories
function updateCategoryStates() {
    document.querySelectorAll('.category-option').forEach(option => {
        const checkbox = option.querySelector('input[type="checkbox"]');
        // Disable unselected categories if max limit is reached
        if (selectedMainCategories.size >= maxMainCategories && !checkbox.checked) {
            option.classList.add('disabled');
        } else {
            option.classList.remove('disabled');
        }
    });
}

// Function to update the enabled/disabled state of subcategories
function updateSubcategoryStates() {
    let totalSelectedSubcategories = 0;
    // Count all selected subcategories
    document.querySelectorAll('.subcategory-label input[type="checkbox"]').forEach(checkbox => {
        if (checkbox.checked) {
            totalSelectedSubcategories++;
        }
    });

    // Disable unselected subcategories if max limit is reached
    document.querySelectorAll('.subcategory-label').forEach(label => {
        const checkbox = label.querySelector('input[type="checkbox"]');
        if (totalSelectedSubcategories >= maxTotalSubcategories && !checkbox.checked) {
            label.classList.add('disabled');
        } else {
            label.classList.remove('disabled');
        }
    });
}

// Event listeners for subcategory selection
document.querySelectorAll('.subcategory-label').forEach(label => {
    label.addEventListener('click', function(event) {
        const checkbox = this.querySelector('input[type="checkbox"]');
        
        // Prevent selection if subcategory is disabled and not already checked
        if (this.classList.contains('disabled') && !checkbox.checked) {
            event.preventDefault();
            return;
        }

        // Toggle subcategory selection
        checkbox.checked = !checkbox.checked;
        this.classList.toggle('selected', checkbox.checked);
        
        // Update subcategory states after change
        updateSubcategoryStates();
    });
});

// Event listener for form submission
document.getElementById('titleForm').addEventListener('submit', function(event) {
    event.preventDefault();

    // Show loading spinner and disable button
    const spinner = document.getElementById('loadingSpinner');
    const button = document.getElementById('generateButton');
    spinner.style.display = 'block';
    button.disabled = true;
    button.textContent = 'Generating...';

    // Prepare form data and CSRF token
    const formData = new FormData(this);
    const csrfToken = formData.get('csrfmiddlewaretoken');

    // Clear and update selected categories display
    const selectedCategoriesPillsDiv = document.getElementById('selectedCategoriesPills');
    const selectedSubcategoriesPillsDiv = document.getElementById('selectedSubcategoriesPills');
    selectedCategoriesPillsDiv.innerHTML = '';
    selectedSubcategoriesPillsDiv.innerHTML = '';

    // Display selected main categories
    const currentSelectedMainCategories = Array.from(selectedMainCategories);
    currentSelectedMainCategories.forEach(cat => {
        selectedCategoriesPillsDiv.innerHTML += `<div class="category-pill">${cat}</div>`;
    });

    // Display selected subcategories
    currentSelectedMainCategories.forEach(mainCat => {
        const subcategoryContainer = document.getElementById(`subcategories_for_${mainCat}`);
        if (subcategoryContainer) {
            subcategoryContainer.querySelectorAll(`input[name="subcategories_${mainCat}"]:checked`).forEach(subcatCheckbox => {
                selectedSubcategoriesPillsDiv.innerHTML += `<div class="category-pill subcategory-pill">${mainCat}: ${subcatCheckbox.value}</div>`;
            });
        }
    });

    // Show/hide selected categories section
    document.getElementById('selectedCategoriesSection').style.display = (currentSelectedMainCategories.length || selectedSubcategoriesPillsDiv.children.length) ? 'block' : 'none';

    // Send AJAX request to generate titles
    fetch('/', { 
        method: 'POST',
        body: formData,
        headers: {
            'X-Requested-With': 'XMLHttpRequest',
            'X-CSRFToken': csrfToken
        }
    })
    .then(response => response.json())
    .then(data => {
        // Display error message if any
        const errorMessage = document.getElementById('errorMessage');
        errorMessage.textContent = data.error_message || '';
        errorMessage.style.display = data.error_message ? 'block' : 'none';

        // Display generated titles
        const titleList = document.getElementById('titleList');
        titleList.innerHTML = '';
        data.generated_titles.forEach(title => {
            titleList.innerHTML += `<div class="title-display">${title}</div>`;
        });
        document.getElementById('generatedTitlesSection').style.display = data.generated_titles.length ? 'block' : 'none';
    })
    .catch(error => {
        // Handle errors
        console.error('Error:', error);
        document.getElementById('errorMessage').textContent = 'An error occurred. Please try again.';
        document.getElementById('errorMessage').style.display = 'block';
    })
    .finally(() => {
        // Hide spinner and enable button
        spinner.style.display = 'none';
        button.disabled = false;
        button.textContent = 'Generate Titles';
    });
});