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

// Load Data on Page Load
window.onload = function() {
    updateBotStatus();
};


