function login() {

}


function flipButton() {
    const button = document.getElementById("accountbtn");
    const loginTitle = document.getElementById("loginTitle");
    const sendLogin = document.getElementById("sendLoginRequest")

    const usernameText = document.getElementById("username").value;
    const passwordText = document.getElementById("password").value;

    button.addEventListener(("click"), () => {
        if (button.textContent === "Sign up") {
            button.textContent = "login"
            loginTitle.textContent = "Login"
            sendLogin.textContent = "Login"


        } else {
            button.textContent = "Create Account"
            loginTitle.textContent = "Create Account"
            sendLogin.textContent = "Create Account"
        }
    });


    sendLogin.addEventListener(("click"), () => {

    })
}

document.addEventListener("DOMContentLoaded", flipButton);
