document.addEventListener('DOMContentLoaded', () => {
    const backBtn = document.getElementById('back');
    backBtn.addEventListener('click', () => {
        window.history.back();
    });
})