# Each triple is a tuple: (entity, "isA", property_value) or (entity, "isAn", property_value) for activities.
# Properties are strings like "Device", "Game", "Food", "Activity", "Location", "Concept", etc.
# This allows restricting templates to compatible entities.
ENTITY_PROPERTY_TRIPLES = [
    # Tech
    ("iPhone", "isA", "Device"), ("Samsung Galaxy", "isA", "Device"), ("Google Pixel", "isA", "Device"), ("OnePlus", "isA", "Device"), ("Xiaomi", "isA", "Device"),
    ("MacBook", "isA", "Device"), ("Dell XPS", "isA", "Device"), ("HP Spectre", "isA", "Device"), ("Lenovo ThinkPad", "isA", "Device"), ("Gaming Laptops", "isA", "Device"),
    ("Smartwatches", "isA", "Device"), ("Drones", "isA", "Device"), ("Action Cameras", "isA", "Device"), ("Portable Speakers", "isA", "Device"), ("VR Headsets", "isA", "Device"),
    ("ChatGPT", "isA", "Concept"), ("Midjourney", "isA", "Concept"), ("Bard", "isA", "Concept"), ("AI Ethics", "isA", "Concept"), ("Machine Learning", "isA", "Concept"),
    ("Python", "isA", "Concept"), ("JavaScript", "isA", "Concept"), ("Java", "isA", "Concept"), ("Web Development", "isA", "Concept"), ("Mobile App Development", "isA", "Concept"),
    ("Smart Lights", "isA", "Device"), ("Smart Thermostats", "isA", "Device"), ("Security Cameras", "isA", "Device"), ("Voice Assistants", "isA", "Device"), ("Smart Locks", "isA", "Device"),

    # Gaming
    ("Valorant", "isA", "Game"), ("League of Legends", "isA", "Game"), ("Cyberpunk 2077", "isA", "Game"), ("Steam", "isA", "Concept"), ("Gaming PCs", "isA", "Device"),
    ("PlayStation 5", "isA", "Device"), ("Xbox Series X", "isA", "Device"), ("Nintendo Switch", "isA", "Device"), ("Console Exclusives", "isA", "Concept"), ("Retro Consoles", "isA", "Device"),
    ("Genshin Impact", "isA", "Game"), ("Call of Duty Mobile", "isA", "Game"), ("Among Us", "isA", "Game"), ("Clash Royale", "isA", "Game"), ("Mobile Esports", "isA", "Activity"),
    ("NES", "isA", "Device"), ("Super Nintendo", "isA", "Device"), ("Sega Genesis", "isA", "Device"), ("Arcade Games", "isA", "Game"), ("Emulation", "isA", "Concept"),
    ("Dota 2", "isA", "Game"), ("CS:GO", "isA", "Game"), ("Overwatch", "isA", "Game"), ("Esports Tournaments", "isA", "Activity"), ("Pro Gamers", "isA", "Concept"),
    ("Indie Games", "isA", "Game"), ("AAA Titles", "isA", "Game"), ("Game Critics", "isA", "Concept"), ("Early Access Games", "isA", "Game"), ("Remakes", "isA", "Game"),

    # Cooking
    ("Sourdough", "isA", "Food"), ("Cupcakes", "isA", "Food"), ("Cookies", "isA", "Food"), ("Cakes", "isA", "Food"), ("Bread Making", "isA", "Activity"),
    ("One-Pan Dinners", "isA", "Food"), ("30-Minute Meals", "isA", "Food"), ("Meal Prep", "isA", "Activity"), ("Sheet Pan Recipes", "isA", "Food"), ("Pasta Dishes", "isA", "Food"),
    ("Plant-Based Recipes", "isA", "Food"), ("Vegan Desserts", "isA", "Food"), ("Tofu Dishes", "isA", "Food"), ("Meat Substitutes", "isA", "Food"), ("Vegan Baking", "isA", "Activity"),
    ("Chocolate Cake", "isA", "Food"), ("Ice Cream", "isA", "Food"), ("Pies", "isA", "Food"), ("Puddings", "isA", "Food"), ("Cheesecake", "isA", "Food"),
    ("BBQ Ribs", "isA", "Food"), ("Steak", "isA", "Food"), ("Burgers", "isA", "Food"), ("Grilled Vegetables", "isA", "Food"), ("Smoked Meats", "isA", "Food"),
    ("Italian Cuisine", "isA", "Food"), ("Mexican Food", "isA", "Food"), ("Sushi", "isA", "Food"), ("Indian Curries", "isA", "Food"), ("Thai Dishes", "isA", "Food"),
    ("Vegan", "isA", "Concept"), ("Italian Cuisine", "isA", "Concept"), ("International", "isA", "Concept"),

    # Travel
    ("Hostels", "isA", "Location"), ("Backpacking", "isA", "Activity"), ("Couchsurfing", "isA", "Activity"), ("Cheap Flights", "isA", "Concept"), ("Travel Hacks", "isA", "Concept"),
    ("5-Star Resorts", "isA", "Location"), ("Private Villas", "isA", "Location"), ("First Class Travel", "isA", "Activity"), ("Yacht Charters", "isA", "Activity"), ("Fine Dining Experiences", "isA", "Activity"),
    ("Hiking", "isA", "Activity"), ("Scuba Diving", "isA", "Activity"), ("Skiing", "isA", "Activity"), ("Camping", "isA", "Activity"), ("Safari", "isA", "Activity"),
    ("Paris", "isA", "Location"), ("Tokyo", "isA", "Location"), ("New York City", "isA", "Location"), ("Rome", "isA", "Location"), ("London", "isA", "Location"),
    ("Route 66", "isA", "Location"), ("Cross-Country Trips", "isA", "Activity"), ("Van Life", "isA", "Activity"), ("Scenic Drives", "isA", "Activity"), ("Family Road Trips", "isA", "Activity"),
    ("Underrated Destinations", "isA", "Location"), ("Secret Beaches", "isA", "Location"), ("Local Spots", "isA", "Location"), ("Unexplored Trails", "isA", "Location"), ("Off-the-Beaten-Path", "isA", "Location"),
    ("Budget Travel", "isA", "Concept"), ("Luxury", "isA", "Concept"),

    # Vlog
    ("Morning Routine", "isA", "Activity"), ("Evening Routine", "isA", "Activity"), ("Productivity Hacks", "isA", "Concept"), ("What I Eat In A Day", "isA", "Activity"), ("Day in the Life", "isA", "Activity"),
    ("Family Vacations", "isA", "Activity"), ("Parenting Tips", "isA", "Concept"), ("Kids Activities", "isA", "Activity"), ("Family Challenges", "isA", "Activity"), ("Family Dinners", "isA", "Activity"),
    ("Study Tips", "isA", "Concept"), ("Dorm Tours", "isA", "Activity"), ("College Life", "isA", "Concept"), ("Exam Prep", "isA", "Activity"), ("Budgeting for Students", "isA", "Concept"),
    ("Office Vlogs", "isA", "Activity"), ("Work-from-Home Tips", "isA", "Concept"), ("Career Advice", "isA", "Concept"), ("Productivity at Work", "isA", "Concept"), ("Freelance Life", "isA", "Concept"),
    ("Travel Diaries", "isA", "Activity"), ("Packing Guides", "isA", "Concept"), ("Destination Guides", "isA", "Concept"), ("Solo Travel", "isA", "Activity"), ("Couple Travel", "isA", "Activity"),

    # Tutorial
    ("Photoshop Tutorials", "isA", "Concept"), ("Excel Tips", "isA", "Concept"), ("Video Editing", "isA", "Activity"), ("Coding Basics", "isA", "Concept"), ("Graphic Design Software", "isA", "Concept"),
    ("Home Repairs", "isA", "Activity"), ("Craft Projects", "isA", "Activity"), ("Furniture Restoration", "isA", "Activity"), ("Gardening Tips", "isA", "Concept"), ("Car Maintenance", "isA", "Activity"),
    ("Drawing Lessons", "isA", "Activity"), ("Painting Techniques", "isA", "Concept"), ("Digital Art Tutorials", "isA", "Concept"), ("Sculpting Basics", "isA", "Activity"), ("Art for Beginners", "isA", "Concept"),
    ("Organization Tips", "isA", "Concept"), ("Money Saving Hacks", "isA", "Concept"), ("Productivity Hacks", "isA", "Concept"), ("Cleaning Hacks", "isA", "Concept"), ("Time Management", "isA", "Concept"),
    ("Math Explanations", "isA", "Concept"), ("Science Experiments", "isA", "Activity"), ("Language Learning", "isA", "Activity"), ("History Lessons", "isA", "Concept"), ("Coding for Kids", "isA", "Concept"),

    # Review
    ("Smartphone Reviews", "isA", "Concept"), ("Laptop Reviews", "isA", "Concept"), ("Beauty Product Reviews", "isA", "Concept"), ("Home Appliance Reviews", "isA", "Concept"), ("Gadget Reviews", "isA", "Concept"),
    ("New Releases", "isA", "Concept"), ("Classic Films", "isA", "Concept"), ("Netflix Reviews", "isA", "Concept"), ("Horror Movies", "isA", "Concept"), ("Comedy Films", "isA", "Concept"),
    ("Fiction Books", "isA", "Concept"), ("Non-Fiction Books", "isA", "Concept"), ("Bestsellers", "isA", "Concept"), ("Genre Spotlights", "isA", "Concept"), ("Book Club Picks", "isA", "Concept"),
    ("Fine Dining", "isA", "Activity"), ("Fast Food", "isA", "Food"), ("Local Eateries", "isA", "Location"), ("International Cuisine", "isA", "Food"), ("Coffee Shops", "isA", "Location"),
    ("PC Game Reviews", "isA", "Concept"), ("Console Game Reviews", "isA", "Concept"), ("Indie Game Reviews", "isA", "Concept"), ("Retro Game Reviews", "isA", "Concept"), ("Mobile Game Reviews", "isA", "Concept"),

    # Challenge
    ("Spicy Food Challenge", "isA", "Activity"), ("Eating Only One Color Food", "isA", "Activity"), ("Cooking Challenges", "isA", "Activity"), ("Blindfolded Taste Test", "isA", "Activity"), ("No-Cook Challenge", "isA", "Activity"),
    ("30-Day Workout Challenge", "isA", "Activity"), ("Yoga Challenge", "isA", "Activity"), ("Push-Up Challenge", "isA", "Activity"), ("Running Challenges", "isA", "Activity"), ("Weight Loss Challenge", "isA", "Activity"),
    ("24 Hour Overnight Challenge", "isA", "Activity"), ("24 Hour Gaming Challenge", "isA", "Activity"), ("24 Hour No Sleep Challenge", "isA", "Activity"), ("24 Hour Survival Challenge", "isA", "Activity"),
    ("TikTok Challenges", "isA", "Activity"), ("Viral Challenges", "isA", "Activity"), ("Social Media Challenges", "isA", "Activity"), ("Dance Challenges", "isA", "Activity"), ("Transformation Challenges", "isA", "Activity"),
    ("TikTok Challenges", "isA", "Concept"), ("Viral Challenges", "isA", "Concept"), ("Social Media Challenges", "isA", "Concept"),

    # Comedy
    ("Character Comedy", "isA", "Concept"), ("Situational Comedy", "isA", "Concept"), ("Parody Sketches", "isA", "Concept"), ("Short Films", "isA", "Activity"), ("Improv Comedy", "isA", "Activity"),
    ("Comedy Specials", "isA", "Concept"), ("Open Mic Nights", "isA", "Activity"), ("Jokes", "isA", "Concept"), ("Storytelling Comedy", "isA", "Activity"), ("Observational Humor", "isA", "Concept"),
    ("Public Pranks", "isA", "Activity"), ("Friend Pranks", "isA", "Activity"), ("Family Pranks", "isA", "Activity"), ("Office Pranks", "isA", "Activity"), ("Hidden Camera Pranks", "isA", "Activity"),
    ("Movie Parodies", "isA", "Concept"), ("Song Parodies", "isA", "Concept"), ("Commercial Parodies", "isA", "Concept"), ("Political Satire", "isA", "Concept"), ("Pop Culture Parodies", "isA", "Concept"),
    ("Funny Videos Reactions", "isA", "Activity"), ("Music Video Reactions", "isA", "Activity"), ("Movie Trailer Reactions", "isA", "Activity"), ("Gaming Reactions", "isA", "Activity"), ("Cringe Reactions", "isA", "Activity"),
]

# Define categories and subcategories using triples
# (subcategory, "isSubcategoryOf", main_category)
CATEGORY_SUBCATEGORY_TRIPLES = [
    # Tech
    ("Smartphones", "isSubcategoryOf", "Tech"),
    ("Laptops", "isSubcategoryOf", "Tech"),
    ("Gadgets", "isSubcategoryOf", "Tech"),
    ("AI", "isSubcategoryOf", "Tech"),
    ("Programming", "isSubcategoryOf", "Tech"),
    ("Smart Home", "isSubcategoryOf", "Tech"),
    # Gaming
    ("PC Gaming", "isSubcategoryOf", "Gaming"),
    ("Console", "isSubcategoryOf", "Gaming"),
    ("Mobile Games", "isSubcategoryOf", "Gaming"),
    ("Retro", "isSubcategoryOf", "Gaming"),
    ("Esports", "isSubcategoryOf", "Gaming"),
    ("Game Reviews", "isSubcategoryOf", "Gaming"),
    # Cooking
    ("Baking", "isSubcategoryOf", "Cooking"),
    ("Quick Meals", "isSubcategoryOf", "Cooking"),
    ("Vegan", "isSubcategoryOf", "Cooking"),
    ("Desserts", "isSubcategoryOf", "Cooking"),
    ("Grilling", "isSubcategoryOf", "Cooking"),
    ("International", "isSubcategoryOf", "Cooking"),
    # Travel
    ("Budget Travel", "isSubcategoryOf", "Travel"),
    ("Luxury", "isSubcategoryOf", "Travel"),
    ("Adventure", "isSubcategoryOf", "Travel"),
    ("City Guides", "isSubcategoryOf", "Travel"),
    ("Road Trips", "isSubcategoryOf", "Travel"),
    ("Hidden Gems", "isSubcategoryOf", "Travel"),
    # Vlog
    ("Daily Life", "isSubcategoryOf", "Vlog"),
    ("Family", "isSubcategoryOf", "Vlog"),
    ("Student Life", "isSubcategoryOf", "Vlog"),
    ("Work Life", "isSubcategoryOf", "Vlog"),
    ("Travel Vlog", "isSubcategoryOf", "Vlog"),
    # Tutorial
    ("Software", "isSubcategoryOf", "Tutorial"),
    ("DIY", "isSubcategoryOf", "Tutorial"),
    ("Art", "isSubcategoryOf", "Tutorial"),
    ("Life Hacks", "isSubcategoryOf", "Tutorial"),
    ("Educational", "isSubcategoryOf", "Tutorial"),
    # Review
    ("Product Review", "isSubcategoryOf", "Review"),
    ("Movie Review", "isSubcategoryOf", "Review"),
    ("Book Review", "isSubcategoryOf", "Review"),
    ("Restaurant Review", "isSubcategoryOf", "Review"),
    ("Game Review", "isSubcategoryOf", "Review"),
    # Challenge
    ("Food Challenge", "isSubcategoryOf", "Challenge"),
    ("Fitness Challenge", "isSubcategoryOf", "Challenge"),
    ("24 Hour Challenge", "isSubcategoryOf", "Challenge"),
    ("Trending Challenges", "isSubcategoryOf", "Challenge"),
    # Comedy
    ("Sketches", "isSubcategoryOf", "Comedy"),
    ("Stand-up", "isSubcategoryOf", "Comedy"),
    ("Pranks", "isSubcategoryOf", "Comedy"),
    ("Parodies", "isSubcategoryOf", "Comedy"),
    ("Reaction Videos", "isSubcategoryOf", "Comedy"),
]

# (entity, "isEntityOf", subcategory)
SUBCATEGORY_ENTITY_TRIPLES = [
    # Tech - Smartphones
    ("iPhone", "isEntityOf", "Smartphones"),
    ("Samsung Galaxy", "isEntityOf", "Smartphones"),
    ("Google Pixel", "isEntityOf", "Smartphones"),
    ("OnePlus", "isEntityOf", "Smartphones"),
    ("Xiaomi", "isEntityOf", "Smartphones"),
    # Tech - Laptops
    ("MacBook", "isEntityOf", "Laptops"),
    ("Dell XPS", "isEntityOf", "Laptops"),
    ("HP Spectre", "isEntityOf", "Laptops"),
    ("Lenovo ThinkPad", "isEntityOf", "Laptops"),
    ("Gaming Laptops", "isEntityOf", "Laptops"),
    # Tech - Gadgets
    ("Smartwatches", "isEntityOf", "Gadgets"),
    ("Drones", "isEntityOf", "Gadgets"),
    ("Action Cameras", "isEntityOf", "Gadgets"),
    ("Portable Speakers", "isEntityOf", "Gadgets"),
    ("VR Headsets", "isEntityOf", "Gadgets"),
    # Tech - AI
    ("ChatGPT", "isEntityOf", "AI"),
    ("Midjourney", "isEntityOf", "AI"),
    ("Bard", "isEntityOf", "AI"),
    ("AI Ethics", "isEntityOf", "AI"),
    ("Machine Learning", "isEntityOf", "AI"),
    # Tech - Programming
    ("Python", "isEntityOf", "Programming"),
    ("JavaScript", "isEntityOf", "Programming"),
    ("Java", "isEntityOf", "Programming"),
    ("Web Development", "isEntityOf", "Programming"),
    ("Mobile App Development", "isEntityOf", "Programming"),
    # Tech - Smart Home
    ("Smart Lights", "isEntityOf", "Smart Home"),
    ("Smart Thermostats", "isEntityOf", "Smart Home"),
    ("Security Cameras", "isEntityOf", "Smart Home"),
    ("Voice Assistants", "isEntityOf", "Smart Home"),
    ("Smart Locks", "isEntityOf", "Smart Home"),

    # Gaming - PC Gaming
    ("Valorant", "isEntityOf", "PC Gaming"),
    ("League of Legends", "isEntityOf", "PC Gaming"),
    ("Cyberpunk 2077", "isEntityOf", "PC Gaming"),
    ("Steam", "isEntityOf", "PC Gaming"),
    ("Gaming PCs", "isEntityOf", "PC Gaming"),
    # Gaming - Console
    ("PlayStation 5", "isEntityOf", "Console"),
    ("Xbox Series X", "isEntityOf", "Console"),
    ("Nintendo Switch", "isEntityOf", "Console"),
    ("Console Exclusives", "isEntityOf", "Console"),
    ("Retro Consoles", "isEntityOf", "Console"),
    # Gaming - Mobile Games
    ("Genshin Impact", "isEntityOf", "Mobile Games"),
    ("Call of Duty Mobile", "isEntityOf", "Mobile Games"),
    ("Among Us", "isEntityOf", "Mobile Games"),
    ("Clash Royale", "isEntityOf", "Mobile Games"),
    ("Mobile Esports", "isEntityOf", "Mobile Games"),
    # Gaming - Retro
    ("NES", "isEntityOf", "Retro"),
    ("Super Nintendo", "isEntityOf", "Retro"),
    ("Sega Genesis", "isEntityOf", "Retro"),
    ("Arcade Games", "isEntityOf", "Retro"),
    ("Emulation", "isEntityOf", "Retro"),
    # Gaming - Esports
    ("Dota 2", "isEntityOf", "Esports"),
    ("CS:GO", "isEntityOf", "Esports"),
    ("Overwatch", "isEntityOf", "Esports"),
    ("Esports Tournaments", "isEntityOf", "Esports"),
    ("Pro Gamers", "isEntityOf", "Esports"),
    # Gaming - Game Reviews
    ("Indie Games", "isEntityOf", "Game Reviews"),
    ("AAA Titles", "isEntityOf", "Game Reviews"),
    ("Game Critics", "isEntityOf", "Game Reviews"),
    ("Early Access Games", "isEntityOf", "Game Reviews"),
    ("Remakes", "isEntityOf", "Game Reviews"),

    # Cooking - Baking
    ("Sourdough", "isEntityOf", "Baking"),
    ("Cupcakes", "isEntityOf", "Baking"),
    ("Cookies", "isEntityOf", "Baking"),
    ("Cakes", "isEntityOf", "Baking"),
    ("Bread Making", "isEntityOf", "Baking"),
    # Cooking - Quick Meals
    ("One-Pan Dinners", "isEntityOf", "Quick Meals"),
    ("30-Minute Meals", "isEntityOf", "Quick Meals"),
    ("Meal Prep", "isEntityOf", "Quick Meals"),
    ("Sheet Pan Recipes", "isEntityOf", "Quick Meals"),
    ("Pasta Dishes", "isEntityOf", "Quick Meals"),
    # Cooking - Vegan
    ("Plant-Based Recipes", "isEntityOf", "Vegan"),
    ("Vegan Desserts", "isEntityOf", "Vegan"),
    ("Tofu Dishes", "isEntityOf", "Vegan"),
    ("Meat Substitutes", "isEntityOf", "Vegan"),
    ("Vegan Baking", "isEntityOf", "Vegan"),
    # Cooking - Desserts
    ("Chocolate Cake", "isEntityOf", "Desserts"),
    ("Ice Cream", "isEntityOf", "Desserts"),
    ("Pies", "isEntityOf", "Desserts"),
    ("Puddings", "isEntityOf", "Desserts"),
    ("Cheesecake", "isEntityOf", "Desserts"),
    # Cooking - Grilling
    ("BBQ Ribs", "isEntityOf", "Grilling"),
    ("Steak", "isEntityOf", "Grilling"),
    ("Burgers", "isEntityOf", "Grilling"),
    ("Grilled Vegetables", "isEntityOf", "Grilling"),
    ("Smoked Meats", "isEntityOf", "Grilling"),
    # Cooking - International
    ("Italian Cuisine", "isEntityOf", "International"),
    ("Mexican Food", "isEntityOf", "International"),
    ("Sushi", "isEntityOf", "International"),
    ("Indian Curries", "isEntityOf", "International"),
    ("Thai Dishes", "isEntityOf", "International"),

    # Travel - Budget Travel
    ("Hostels", "isEntityOf", "Budget Travel"),
    ("Backpacking", "isEntityOf", "Budget Travel"),
    ("Couchsurfing", "isEntityOf", "Budget Travel"),
    ("Cheap Flights", "isEntityOf", "Budget Travel"),
    ("Travel Hacks", "isEntityOf", "Budget Travel"),
    # Travel - Luxury
    ("5-Star Resorts", "isEntityOf", "Luxury"),
    ("Private Villas", "isEntityOf", "Luxury"),
    ("First Class Travel", "isEntityOf", "Luxury"),
    ("Yacht Charters", "isEntityOf", "Luxury"),
    ("Fine Dining Experiences", "isEntityOf", "Luxury"),
    # Travel - Adventure
    ("Hiking", "isEntityOf", "Adventure"),
    ("Scuba Diving", "isEntityOf", "Adventure"),
    ("Skiing", "isEntityOf", "Adventure"),
    ("Camping", "isEntityOf", "Adventure"),
    ("Safari", "isEntityOf", "Adventure"),
    # Travel - City Guides
    ("Paris", "isEntityOf", "City Guides"),
    ("Tokyo", "isEntityOf", "City Guides"),
    ("New York City", "isEntityOf", "City Guides"),
    ("Rome", "isEntityOf", "City Guides"),
    ("London", "isEntityOf", "City Guides"),
    # Travel - Road Trips
    ("Route 66", "isEntityOf", "Road Trips"),
    ("Cross-Country Trips", "isEntityOf", "Road Trips"),
    ("Van Life", "isEntityOf", "Road Trips"),
    ("Scenic Drives", "isEntityOf", "Road Trips"),
    ("Family Road Trips", "isEntityOf", "Road Trips"),
    # Travel - Hidden Gems
    ("Underrated Destinations", "isEntityOf", "Hidden Gems"),
    ("Secret Beaches", "isEntityOf", "Hidden Gems"),
    ("Local Spots", "isEntityOf", "Hidden Gems"),
    ("Unexplored Trails", "isEntityOf", "Hidden Gems"),
    ("Off-the-Beaten-Path", "isEntityOf", "Hidden Gems"),

    # Vlog - Daily Life
    ("Morning Routine", "isEntityOf", "Daily Life"),
    ("Evening Routine", "isEntityOf", "Daily Life"),
    ("Productivity Hacks", "isEntityOf", "Daily Life"),
    ("What I Eat In A Day", "isEntityOf", "Daily Life"),
    ("Day in the Life", "isEntityOf", "Daily Life"),
    # Vlog - Family
    ("Family Vacations", "isEntityOf", "Family"),
    ("Parenting Tips", "isEntityOf", "Family"),
    ("Kids Activities", "isEntityOf", "Family"),
    ("Family Challenges", "isEntityOf", "Family"),
    ("Family Dinners", "isEntityOf", "Family"),
    # Vlog - Student Life
    ("Study Tips", "isEntityOf", "Student Life"),
    ("Dorm Tours", "isEntityOf", "Student Life"),
    ("College Life", "isEntityOf", "Student Life"),
    ("Exam Prep", "isEntityOf", "Student Life"),
    ("Budgeting for Students", "isEntityOf", "Student Life"),
    # Vlog - Work Life
    ("Office Vlogs", "isEntityOf", "Work Life"),
    ("Work-from-Home Tips", "isEntityOf", "Work Life"),
    ("Career Advice", "isEntityOf", "Work Life"),
    ("Productivity at Work", "isEntityOf", "Work Life"),
    ("Freelance Life", "isEntityOf", "Work Life"),
    # Vlog - Travel Vlog
    ("Travel Diaries", "isEntityOf", "Travel Vlog"),
    ("Packing Guides", "isEntityOf", "Travel Vlog"),
    ("Destination Guides", "isEntityOf", "Travel Vlog"),
    ("Solo Travel", "isEntityOf", "Travel Vlog"),
    ("Couple Travel", "isEntityOf", "Travel Vlog"),

    # Tutorial - Software
    ("Photoshop Tutorials", "isEntityOf", "Software"),
    ("Excel Tips", "isEntityOf", "Software"),
    ("Video Editing", "isEntityOf", "Software"),
    ("Coding Basics", "isEntityOf", "Software"),
    ("Graphic Design Software", "isEntityOf", "Software"),
    # Tutorial - DIY
    ("Home Repairs", "isEntityOf", "DIY"),
    ("Craft Projects", "isEntityOf", "DIY"),
    ("Furniture Restoration", "isEntityOf", "DIY"),
    ("Gardening Tips", "isEntityOf", "DIY"),
    ("Car Maintenance", "isEntityOf", "DIY"),
    # Tutorial - Art
    ("Drawing Lessons", "isEntityOf", "Art"),
    ("Painting Techniques", "isEntityOf", "Art"),
    ("Digital Art Tutorials", "isEntityOf", "Art"),
    ("Sculpting Basics", "isEntityOf", "Art"),
    ("Art for Beginners", "isEntityOf", "Art"),
    # Tutorial - Life Hacks
    ("Organization Tips", "isEntityOf", "Life Hacks"),
    ("Money Saving Hacks", "isEntityOf", "Life Hacks"),
    ("Productivity Hacks", "isEntityOf", "Life Hacks"),
    ("Cleaning Hacks", "isEntityOf", "Life Hacks"),
    ("Time Management", "isEntityOf", "Life Hacks"),
    # Tutorial - Educational
    ("Math Explanations", "isEntityOf", "Educational"),
    ("Science Experiments", "isEntityOf", "Educational"),
    ("Language Learning", "isEntityOf", "Educational"),
    ("History Lessons", "isEntityOf", "Educational"),
    ("Coding for Kids", "isEntityOf", "Educational"),

    # Review - Product Review
    ("Smartphone Reviews", "isEntityOf", "Product Review"),
    ("Laptop Reviews", "isEntityOf", "Product Review"),
    ("Beauty Product Reviews", "isEntityOf", "Product Review"),
    ("Home Appliance Reviews", "isEntityOf", "Product Review"),
    ("Gadget Reviews", "isEntityOf", "Product Review"),
    # Review - Movie Review
    ("New Releases", "isEntityOf", "Movie Review"),
    ("Classic Films", "isEntityOf", "Movie Review"),
    ("Netflix Reviews", "isEntityOf", "Movie Review"),
    ("Horror Movies", "isEntityOf", "Movie Review"),
    ("Comedy Films", "isEntityOf", "Movie Review"),
    # Review - Book Review
    ("Fiction Books", "isEntityOf", "Book Review"),
    ("Non-Fiction Books", "isEntityOf", "Book Review"),
    ("Bestsellers", "isEntityOf", "Book Review"),
    ("Genre Spotlights", "isEntityOf", "Book Review"),
    ("Book Club Picks", "isEntityOf", "Book Review"),
    # Review - Restaurant Review
    ("Fine Dining", "isEntityOf", "Restaurant Review"),
    ("Fast Food", "isEntityOf", "Restaurant Review"),
    ("Local Eateries", "isEntityOf", "Restaurant Review"),
    ("International Cuisine", "isEntityOf", "Restaurant Review"),
    ("Coffee Shops", "isEntityOf", "Restaurant Review"),
    # Review - Game Review
    ("PC Game Reviews", "isEntityOf", "Game Review"),
    ("Console Game Reviews", "isEntityOf", "Game Review"),
    ("Indie Game Reviews", "isEntityOf", "Game Review"),
    ("Retro Game Reviews", "isEntityOf", "Game Review"),
    ("Mobile Game Reviews", "isEntityOf", "Game Review"),

    # Challenge - Food Challenge
    ("Spicy Food Challenge", "isEntityOf", "Food Challenge"),
    ("Eating Only One Color Food", "isEntityOf", "Food Challenge"),
    ("Cooking Challenges", "isEntityOf", "Food Challenge"),
    ("Blindfolded Taste Test", "isEntityOf", "Food Challenge"),
    ("No-Cook Challenge", "isEntityOf", "Food Challenge"),
    # Challenge - Fitness Challenge
    ("30-Day Workout Challenge", "isEntityOf", "Fitness Challenge"),
    ("Yoga Challenge", "isEntityOf", "Fitness Challenge"),
    ("Push-Up Challenge", "isEntityOf", "Fitness Challenge"),
    ("Running Challenges", "isEntityOf", "Fitness Challenge"),
    ("Weight Loss Challenge", "isEntityOf", "Fitness Challenge"),
    # Challenge - 24 Hour Challenge
    ("24 Hour Overnight Challenge", "isEntityOf", "24 Hour Challenge"),
    ("24 Hour Gaming Challenge", "isEntityOf", "24 Hour Challenge"),
    ("24 Hour No Sleep Challenge", "isEntityOf", "24 Hour Challenge"),
    ("24 Hour Survival Challenge", "isEntityOf", "24 Hour Challenge"),
    # Challenge - Trending Challenges
    ("TikTok Challenges", "isEntityOf", "Trending Challenges"),
    ("Viral Challenges", "isEntityOf", "Trending Challenges"),
    ("Social Media Challenges", "isEntityOf", "Trending Challenges"),
    ("Dance Challenges", "isEntityOf", "Trending Challenges"),
    ("Transformation Challenges", "isEntityOf", "Trending Challenges"),

    # Comedy - Sketches
    ("Character Comedy", "isEntityOf", "Sketches"),
    ("Situational Comedy", "isEntityOf", "Sketches"),
    ("Parody Sketches", "isEntityOf", "Sketches"),
    ("Short Films", "isEntityOf", "Sketches"),
    ("Improv Comedy", "isEntityOf", "Sketches"),
    # Comedy - Stand-up
    ("Comedy Specials", "isEntityOf", "Stand-up"),
    ("Open Mic Nights", "isEntityOf", "Stand-up"),
    ("Jokes", "isEntityOf", "Stand-up"),
    ("Storytelling Comedy", "isEntityOf", "Stand-up"),
    ("Observational Humor", "isEntityOf", "Stand-up"),
    # Comedy - Pranks
    ("Public Pranks", "isEntityOf", "Pranks"),
    ("Friend Pranks", "isEntityOf", "Pranks"),
    ("Family Pranks", "isEntityOf", "Pranks"),
    ("Office Pranks", "isEntityOf", "Pranks"),
    ("Hidden Camera Pranks", "isEntityOf", "Pranks"),
    # Comedy - Parodies
    ("Movie Parodies", "isEntityOf", "Parodies"),
    ("Song Parodies", "isEntityOf", "Parodies"),
    ("Commercial Parodies", "isEntityOf", "Parodies"),
    ("Political Satire", "isEntityOf", "Parodies"),
    ("Pop Culture Parodies", "isEntityOf", "Parodies"),
    # Comedy - Reaction Videos
    ("Funny Videos Reactions", "isEntityOf", "Reaction Videos"),
    ("Music Video Reactions", "isEntityOf", "Reaction Videos"),
    ("Movie Trailer Reactions", "isEntityOf", "Reaction Videos"),
    ("Gaming Reactions", "isEntityOf", "Reaction Videos"),
    ("Cringe Reactions", "isEntityOf", "Reaction Videos"),
]

TITLE_TEMPLATES_BY_SLOTS = {
    "1": [
        ("The Ultimate {entity_1} Guide", [[("Device", "isA"), ("Game", "isA"), ("Food", "isA"), ("Activity", "isA")]]),
        ("Mastering {entity_1}: A Complete Tutorial", [[("Concept", "isA"), ("Activity", "isA")]]),
        ("Exploring the World of {entity_1}", [[("Location", "isA"), ("Concept", "isA")]]),
        ("Top 5 {entity_1} Tips You Need to Know", [[("Device", "isA"), ("Activity", "isA"), ("Food", "isA")]]),
        ("My Journey with {entity_1}", [[("Activity", "isA"), ("Concept", "isA")]]),
        ("Everything You Need to Know About {entity_1}", []),  # Unrestricted for flexibility
        ("Unlocking the Secrets of {entity_1}", [[("Concept", "isA")]]),
        ("Beginner's Guide to {entity_1}", [[("Device", "isA"), ("Game", "isA"), ("Activity", "isA")]]),
        ("Advanced {entity_1} Techniques", [[("Concept", "isA"), ("Activity", "isA")]]),
        ("Deep Dive into {entity_1}", [[("Concept", "isA"), ("Location", "isA")]]),
        ("Why I Love {entity_1}", []),
        ("{entity_1} Explained", []),
    ],
    "2": [
        ("Epic {entity_1} Adventure: {entity_2} Edition", [[("Activity", "isA")], [("Device", "isA"), ("Game", "isA"), ("Location", "isA")]]),
        ("Ultimate {entity_1} Guide for {entity_2} Lovers", [[("Concept", "isA"), ("Activity", "isA")], [("Concept", "isA"), ("Food", "isA")]]),
        ("Mind-Blowing {entity_1} Hacks in {entity_2}", [[("Activity", "isA")], [("Location", "isA"), ("Concept", "isA")]]),
        ("{entity_1} Meets {entity_2}: You Won't Believe What Happens", [[("Device", "isA"), ("Food", "isA")], [("Activity", "isA"), ("Game", "isA")]]),
        ("Top 10 {entity_1} Moments in {entity_2}", [[("Activity", "isA")], [("Location", "isA"), ("Game", "isA")]]),
        ("Beginner's Guide to {entity_1} and {entity_2}", [[("Concept", "isA")], [("Concept", "isA")]]),
        ("Comparing {entity_1} vs. {entity_2}: Which is Better?", [[("Device", "isA"), ("Game", "isA")], [("Device", "isA"), ("Game", "isA")]]),
        ("The Future of {entity_1} and {entity_2}", [[("Concept", "isA")], [("Concept", "isA")]]),
        ("How to Combine {entity_1} with {entity_2} for Amazing Results", [[("Food", "isA"), ("Activity", "isA")], [("Food", "isA"), ("Activity", "isA")]]),
        ("From {entity_1} to {entity_2}: My Transformation Story", [[("Activity", "isA")], [("Activity", "isA")]]),
        ("The Truth About {entity_1} and {entity_2}", []),
        ("{entity_1} vs {entity_2}", []),
        ("Combining {entity_1} and {entity_2}", []),
    ],
    "3": [
        ("The Ultimate {entity_1} Guide: From {entity_2} to {entity_3}", [[("Concept", "isA")], [("Location", "isA")], [("Location", "isA")]]),
        ("Exploring {entity_1}, {entity_2}, and {entity_3} in Depth", [[("Location", "isA")], [("Location", "isA")], [("Location", "isA")]]),
        ("My Top Picks for {entity_1}, {entity_2}, and {entity_3}", [[("Device", "isA"), ("Food", "isA")], [("Device", "isA"), ("Food", "isA")], [("Device", "isA"), ("Food", "isA")]]),
        ("The Intersection of {entity_1}, {entity_2}, and {entity_3}", [[("Concept", "isA")], [("Concept", "isA")], [("Concept", "isA")]]),
        ("A Complete Breakdown of {entity_1}, {entity_2}, and {entity_3} Trends", [[("Concept", "isA")], [("Concept", "isA")], [("Concept", "isA")]]),
        ("Level Up Your {entity_1} with {entity_2} and {entity_3} Strategies", [[("Activity", "isA")], [("Concept", "isA")], [("Concept", "isA")]]),
        ("Behind the Scenes: Creating {entity_1}, {entity_2}, and {entity_3} Content", [[("Activity", "isA")], [("Device", "isA")], [("Device", "isA")]]),
        ("The History of {entity_1}, Evolution of {entity_2}, and Future of {entity_3}", [[("Concept", "isA")], [("Concept", "isA")], [("Concept", "isA")]]),
        ("Demystifying {entity_1}, Understanding {entity_2}, and Mastering {entity_3}", [[("Concept", "isA")], [("Concept", "isA")], [("Concept", "isA")]]),
        ("Tips and Tricks for {entity_1}, {entity_2}, and {entity_3} Enthusiasts", [[("Activity", "isA")], [("Activity", "isA")], [("Activity", "isA")]]),
        ("{entity_1}, {entity_2}, and {entity_3}: A Review", []),
        ("My Thoughts on {entity_1}, {entity_2}, and {entity_3}", []),
    ]
}
