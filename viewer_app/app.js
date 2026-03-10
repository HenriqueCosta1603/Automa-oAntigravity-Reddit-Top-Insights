document.addEventListener('DOMContentLoaded', () => {
    
    // Elements
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    const glows = document.querySelectorAll('.glow');
    
    // Render Functions
    const renderCards = (gridId, dataArray, type) => {
        const grid = document.getElementById(gridId);
        grid.innerHTML = ''; // Clear previous

        dataArray.forEach(post => {
            // Format Timestamp
            const date = new Date(post.created_utc * 1000);
            const timeAgo = Math.round((new Date() - date) / (1000 * 60 * 60 * 24));
            const timeString = timeAgo === 0 ? 'Today' : `${timeAgo}d ago`;

            // Create Card elements
            const card = document.createElement('a');
            card.href = post.url;
            card.target = "_blank";
            card.rel = "noopener noreferrer";
            card.className = "card";
            card.setAttribute('data-type', type);

            card.innerHTML = `
                <div class="card-header">
                    <span class="engagement-score">🔥 ${post.engagement_score}</span>
                    <span style="color: var(--text-secondary); font-size: 0.85rem;">
                        💬 ${post.num_comments} | ⬆️ ${post.score}
                    </span>
                </div>
                <h3 class="card-title">${post.title}</h3>
                <div class="card-footer">
                    <div class="author">
                        <span>u/${post.author}</span>
                    </div>
                    <div class="time">${timeString}</div>
                </div>
            `;
            
            grid.appendChild(card);
        });
    };

    // Tab Switching Logic
    const switchTab = (targetId) => {
        // Update Buttons
        tabBtns.forEach(btn => {
            if (btn.dataset.target === targetId) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });

        // Update Content
        tabContents.forEach(content => {
            if (content.id === targetId) {
                content.classList.add('active');
            } else {
                content.classList.remove('active');
            }
        });

        // Update Background Glow
        glows.forEach(glow => {
            if (glow.classList.contains(`${targetId}-glow`)) {
                glow.classList.add('active');
            } else {
                glow.classList.remove('active');
            }
        });
    };

    // Event Listeners for tabs
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            switchTab(btn.dataset.target);
        });
    });

    // Initial Render
    // REDDIT_DATA comes from data.js
    if (typeof REDDIT_DATA !== 'undefined') {
        renderCards('n8n-grid', REDDIT_DATA.n8n, 'n8n');
        renderCards('automation-grid', REDDIT_DATA.automation, 'automation');
    } else {
        console.error("REDDIT_DATA not found. Make sure data.js is loaded first.");
    }

});
