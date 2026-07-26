document.addEventListener("DOMContentLoaded", function(){

    const hamburger = document.getElementById("hamburger");
    const mobileMenu = document.getElementById("mobileMenu");

    if(!hamburger || !mobileMenu){
        return;
    }

    hamburger.addEventListener("click", function(){

        mobileMenu.classList.toggle("open");

        if(mobileMenu.classList.contains("open")){
            hamburger.textContent = "✕";
        }else{
            hamburger.textContent = "☰";
        }

    });

});