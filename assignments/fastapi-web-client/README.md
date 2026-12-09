# 📘 Assignment: Build a Web Front End

## 🎯 Objective

Create a simple, accessible web page with HTML and CSS, then use JavaScript to fetch and display an item from the FastAPI service.

## 📝 Tasks

### 🛠️ Build the Page Structure

#### Description
Create a page where a user can enter an item ID and request that item from the API.

#### Requirements
Completed program should:

- Use the provided `index.html` starter file.
- Include a page heading, a labeled item ID input, and a submit button.
- Include a section where item details and request messages can be displayed.
- Use semantic HTML elements and connect the label to its input.

### 🛠️ Style the Page

#### Description
Use CSS to make the item lookup page clear and comfortable to use on desktop and mobile screens.

#### Requirements
Completed program should:

- Add styles in `styles.css` and link the stylesheet from `index.html`.
- Make the form controls and item details easy to read.
- Keep the page usable on narrow screens.
- Make loading, success, and error messages visually distinguishable.

### 🛠️ Fetch and Display an Item

#### Description
Use JavaScript's `fetch()` to request an item from the teacher-provided FastAPI service and display its details.

#### Requirements
Completed program should:

- Add the API base URL to `app.js` and use the service's `GET /items/{item_id}` endpoint.
- Use the teacher-provided FastAPI service URL, with browser access (CORS) enabled.
- Send a request when the form is submitted without reloading the page.
- Display the item's name, description, and price when the request succeeds.
- Show a loading message while waiting for the response.
- Show a helpful message for an empty item ID, a not-found response, or a network error.

