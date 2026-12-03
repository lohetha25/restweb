# Ex.05 Restaurant Website
## Date:04-11-2026

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in the given URL.

## PROGRAM:
'''
/* GENERAL STYLING */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background-color: #fffaf2;
    color: #333;
}


/* HEADER */

header {
    background-color: #302019;
    color: white;
    padding: 22px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
}

.logo {
    font-size: 28px;
    font-weight: bold;
    color: #f4bd65;
}

nav {
    display: flex;
    gap: 25px;
    flex-wrap: wrap;
}

nav a {
    color: white;
    text-decoration: none;
    font-size: 16px;
}

nav a:hover {
    color: #f4bd65;
}


/* HOME BANNER */

.hero {
    min-height: 520px;

    background-image:
        linear-gradient(
            rgba(0,0,0,0.55),
            rgba(0,0,0,0.55)
        ),
        url("images/hero.jpg.jpeg");

    background-size: cover;
    background-position: center;

    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: white;
    padding: 40px;
}

.hero-content h1 {
    font-size: 48px;
    margin-bottom: 20px;
}

.hero-content h2 {
    color: #f4bd65;
    margin-bottom: 15px;
}

.hero-content p {
    font-size: 18px;
    margin-bottom: 30px;
    line-height: 1.6;
}

.btn {
    display: inline-block;
    background-color: #d97727;
    color: white;
    padding: 13px 28px;
    text-decoration: none;
    border-radius: 5px;
}

.btn:hover {
    background-color: #a94d16;
}


/* ABOUT SECTION */

.about {
    padding: 65px 12%;
    text-align: center;
}

.about h2 {
    font-size: 32px;
    color: #783b20;
    margin-bottom: 20px;
}

.about p {
    line-height: 1.8;
    font-size: 17px;
}


/* PAGE TITLE */

.page-title {
    text-align: center;
    padding: 55px 20px;
    background-color: #f4e4d0;
}

.page-title h1 {
    color: #783b20;
    font-size: 36px;
    margin-bottom: 12px;
}

.page-title p {
    font-size: 17px;
}


/* MENU CONTAINER */

.menu-container {
    padding: 50px 8%;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 25px;
}


/* FOOD CARDS */

.food-card {
    background-color: white;
    padding: 15px;
    text-align: center;
    border-radius: 10px;

    box-shadow: 0 3px 12px rgba(0,0,0,0.12);

    transition: transform 0.3s ease;
    overflow: hidden;
}

.food-card:hover {
    transform: translateY(-7px);
}


/* FOOD IMAGES */

.food-card img {
    width: 100%;
    height: 180px;
    object-fit: cover;
    border-radius: 8px;
    margin-bottom: 15px;
}


/* FOOD NAME */

.food-card h3 {
    color: #783b20;
    font-size: 20px;
    margin-bottom: 12px;
}


/* FOOD DESCRIPTION */

.food-card p {
    color: #666;
    font-size: 15px;
    line-height: 1.5;
    margin-bottom: 15px;
}


/* FOOD PRICE */

.food-card h4 {
    color: #d97727;
    font-size: 20px;
}


/* ADMINISTRATION */

.staff-container {
    padding: 50px 8%;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 30px;
}

.staff-card {
    background-color: white;
    text-align: center;
    padding: 25px;
    border-radius: 10px;

    box-shadow: 0 3px 12px rgba(0,0,0,0.12);
}

.staff-card img {
    width: 150px;
    height: 150px;
    border-radius: 50%;
    object-fit: cover;
    margin-bottom: 18px;
}

.staff-card h3 {
    color: #783b20;
    margin-bottom: 10px;
}

.staff-card p {
    color: #d97727;
}


/* CONTACT PAGE */

.contact-container {
    display: flex;
    justify-content: center;
    padding: 60px 20px;
}

.contact-card {
    background-color: white;
    padding: 40px;
    max-width: 650px;
    width: 100%;
    border-radius: 10px;

    box-shadow: 0 3px 12px rgba(0,0,0,0.12);
}

.contact-card h2 {
    color: #783b20;
    margin-bottom: 25px;
}

.contact-card p {
    margin-bottom: 20px;
    line-height: 1.6;
}


/* FOOTER */

footer {
    background-color: #302019;
    color: white;
    text-align: center;
    padding: 25px;
}


/* RESPONSIVE DESIGN */

@media (max-width: 650px) {

    header {
        flex-direction: column;
        gap: 20px;
    }

    nav {
        justify-content: center;
        gap: 15px;
    }

    .hero-content h1 {
        font-size: 32px;
    }

    .page-title h1 {
        font-size: 28px;
    }

    .menu-container {
        padding: 30px 5%;
    }

}
'''

## OUTPUT:
<img width="1902" height="892" alt="Screenshot 2026-12-04 012259" src="https://github.com/user-attachments/assets/063a7072-1972-4910-8977-96d55dbfd29b" />
<img width="1900" height="647" alt="Screenshot 2026-12-04 012324" src="https://github.com/user-attachments/assets/e6cb364b-6c9a-4f5a-a593-149750d814ca" />
<img width="1890" height="960" alt="Screenshot 2026-12-04 012341" src="https://github.com/user-attachments/assets/c220b750-a272-4860-9046-a99ff03272e5" />
<img width="1892" height="873" alt="Screenshot 2026-12-04 012406" src="https://github.com/user-attachments/assets/6af35e2b-1310-4963-ad30-7c9302c19a7e" />
<img width="1882" height="973" alt="Screenshot 2026-12-04 012423" src="https://github.com/user-attachments/assets/42bbb2d4-5253-4398-a776-d0953497fdbb" />
<img width="1900" height="865" alt="Screenshot 2026-12-04 012438" src="https://github.com/user-attachments/assets/eda9c02d-4fa1-4950-9b66-fa82b682c434" />


## RESULT:
The program for designing software company website using HTML and CSS is completed successfully.
