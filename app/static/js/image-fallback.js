// Image Fallback with Icons
document.addEventListener('DOMContentLoaded', function() {
    // Handle product images
    const productImages = document.querySelectorAll('.product-image img, .product-image-placeholder img');
    
    productImages.forEach(img => {
        // Handle image load errors
        img.addEventListener('error', function() {
            this.style.display = 'none';
            const container = this.closest('.product-image') || this.closest('.product-image-placeholder');
            
            if (container) {
                container.classList.add('no-image');
                
                // Clear any existing content
                container.innerHTML = '';
                
                // Create and add leaf icon
                const icon = document.createElement('i');
                icon.className = 'fas fa-leaf';
                container.appendChild(icon);
            }
        });
        
        // Check if image is already broken on page load
        if (img.complete && !img.naturalHeight) {
            img.style.display = 'none';
            const container = img.closest('.product-image') || img.closest('.product-image-placeholder');
            
            if (container) {
                container.classList.add('no-image');
                container.innerHTML = '';
                
                const icon = document.createElement('i');
                icon.className = 'fas fa-leaf';
                container.appendChild(icon);
            }
        }
    });
    
    // Handle farmer dashboard product images
    const farmerImages = document.querySelectorAll('.product-thumb img');
    farmerImages.forEach(img => {
        img.addEventListener('error', function() {
            this.style.display = 'none';
            const container = this.closest('.product-image') || this.parentElement;
            
            if (container) {
                container.classList.add('no-image');
                const icon = document.createElement('i');
                icon.className = 'fas fa-leaf';
                icon.style.fontSize = '1.5rem';
                icon.style.color = '#2e7d32';
                container.appendChild(icon);
            }
        });
    });
});
