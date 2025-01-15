// Toggle Sidebar
function toggleSidebar() {
    let sidebar = document.querySelector(".sidebar");
    let mainContent = document.querySelector(".main-content");
    let toggleBtn = document.getElementById("toggle-btn");

    if (window.innerWidth <= 768) { // Only toggle on smaller screens
        if (sidebar.style.display === "none" || sidebar.style.display === "") {
            sidebar.style.display = "block";
            toggleBtn.classList.add('active'); // Make button cross
        } else {
            sidebar.style.display = "none";
            mainContent.style.width = "100%";
            toggleBtn.classList.remove('active'); // Revert button to hamburger
        }
    } 
    
    else {
        // For larger screens, maintain the flex layout
        if (sidebar.style.width === "0px" || sidebar.style.width === "") {
        } else {
            sidebar.style.width = "0";
            mainContent.style.width = "100%";
        }
    }
}

// Show/Hide Bot Token
function toggleToken() {
    let tokenSpan = document.getElementById("bot-token");
    if (tokenSpan.innerText === "********") {
        tokenSpan.innerText = "8030073741:AAFP2hXhRpK895WOVvrzSnk_9MsxP-bN8Eg";
    } else {
        tokenSpan.innerText = "********";
    }
}

// Fake Bot Status Update
function updateBotStatus() {
    setTimeout(() => {
        document.getElementById("bot-status").innerText = "🟢 Online";
    }, 1000);
}

// Load categories when the page is loaded
async function loadCategories() {
    const response = await fetch('/get_categories');
    const categories = await response.json();
    const categoryList = document.getElementById("category-list");
    categoryList.innerHTML = '';

    categories.forEach((category, index) => {
        const categoryItem = document.createElement("div");
        categoryItem.classList.add("category-item");

        categoryItem.innerHTML = `
            <div>
                <div class="fields">
                <label>Category</label>
                <input type="text" value="${category.category}" id="category-${index}" />
                </div>
                <div class="fields">
                    <label>Subcategory:</label>
                    <input type="text" value="${category.subcategory}" id="subcategory-${index}" />
                </div>
                <div class="fields">
                    <label>Subcategory Script:</label>
                    <textarea id="subcategoryScript-${index}">${category.subcategoryScript}</textarea>
                </div>
                <button onclick="saveCategory(${index})">Save Changes</button>
                <button onclick="deleteCategory(${index})">Delete</button>
            </div>
            <hr>
        `;
        categoryList.appendChild(categoryItem);
    });
}

// Save changes to an existing category
async function saveCategory(index) {
    const categoryName = document.getElementById(`category-${index}`).value;
    const subcategory = document.getElementById(`subcategory-${index}`).value;
    const subcategoryScript = document.getElementById(`subcategoryScript-${index}`).value;

    const response = await fetch('/edit', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            category: categoryName, // Pass the updated category name
            subcategory: subcategory,
            subcategoryScript: subcategoryScript,
            edit_index: index
        }),
    });

    const result = await response.json();
    alert(result.message);
    loadCategories();  // Reload categories after editing
}

// Delete a category
async function deleteCategory(index) {
    const response = await fetch('/delete_category', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ index: index }),
    });

    const result = await response.json();
    alert(result.message);
    loadCategories();  // Reload categories after deleting
}

// Add a new category
async function addCategory() {
    const newCategory = document.getElementById("newCategory").value;
    const newSubcategory = document.getElementById("newSubcategory").value;
    const newScript = document.getElementById("newScript").value;

    const response = await fetch('/edit', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            category: newCategory,
            subcategory: newSubcategory,
            subcategoryScript: newScript,
        }),
    });

    const result = await response.json();
    alert(result.message);
    loadCategories();  // Reload categories after adding
}

// Load the initial content when the page is loaded
window.onload = async function () {
    updateBotStatus();
    await loadCategories();
};
