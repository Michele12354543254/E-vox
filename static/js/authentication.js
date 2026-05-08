document.addEventListener('DOMContentLoaded', () => {
    const regDiv = document.querySelector('.registration');
    const loginDiv = document.querySelector('.login');
    const showRegBtn = document.getElementById('ShowFormbtn');
    const showLoginBtn = document.getElementById('ShowLogin');
    const backBtn = document.getElementById('back');

    // stato iniziale
    regDiv.classList.add('hidden');   
    loginDiv.classList.add('hidden'); 
    backBtn.classList.add('hidden');

    showRegBtn.addEventListener('click', () => {
        regDiv.classList.remove('hidden');
        regDiv.classList.add("registrationFinal");
        loginDiv.classList.add('hidden');
        showRegBtn.classList.add('btnHidden');
        showLoginBtn.classList.add('btnHidden');
        backBtn.classList.remove('hidden');
    });

    showLoginBtn.addEventListener('click', () => {
        loginDiv.classList.remove('hidden');
        loginDiv.classList.add("loginFinal");
        regDiv.classList.add('hidden');
        showLoginBtn.classList.add('btnHidden');
        showRegBtn.classList.add('btnHidden');
        backBtn.classList.remove('hidden');
    });

    backBtn.addEventListener('click', () => {
        regDiv.classList.add('hidden');
        loginDiv.classList.add('hidden');
        showRegBtn.classList.remove('btnHidden');
        showLoginBtn.classList.remove('btnHidden');
        backBtn.classList.add('hidden');
    });
});
