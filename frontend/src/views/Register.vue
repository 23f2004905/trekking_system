<template>

<div class="register-page">

    <div class="register-container">

        <!-- LEFT SIDE -->

        <div class="left-panel">

            <img
                :src="registerImage"
                class="bg-image"
                alt="TrailScape"
            >

            <div class="overlay"></div>

            <div class="left-content">

                <RouterLink
                    to="/"
                    class="logo"
                >

                    <i class="bi bi-signpost-2-fill"></i>

                    TrailScape

                </RouterLink>

                <p class="tagline">

                    EXPLORE • DISCOVER • BELONG

                </p>

                <h1>

                    Your next adventure
                    starts here.

                </h1>

                <p class="description">

                    Join thousands of explorers discovering breathtaking trekking destinations.

                </p>

                <div class="features">

                    <div class="feature">

                        <i class="bi bi-tree-fill"></i>

                        <div>

                            <h4>Curated Treks</h4>

                            <span>
                                Handpicked treks for every explorer.
                            </span>

                        </div>

                    </div>

                    <div class="feature">

                        <i class="bi bi-shield-check"></i>

                        <div>

                            <h4>Safe & Secure</h4>

                            <span>
                                Experienced trek leaders and safety protocols.
                            </span>

                        </div>

                    </div>

                    <div class="feature">

                        <i class="bi bi-people-fill"></i>

                        <div>

                            <h4>Community</h4>

                            <span>
                                Connect with fellow trekkers.
                            </span>

                        </div>

                    </div>

                </div>

            </div>

        </div>

        <!-- RIGHT SIDE -->

        <div class="right-panel">

            <div class="register-box">

                <h2>Create Account</h2>

                <p class="subtitle">

                    Register and begin your trekking journey.

                </p>

                <form @submit.prevent="register">

                    <!-- FULL NAME -->

                    <div class="input-group full">

                        <label>

                            Full Name

                        </label>

                        <input
                            v-model="fullname"
                            type="text"
                            placeholder="Enter your full name"
                            required
                        >

                    </div>

                    <!-- ROW -->

                    <div class="row">

                        <div class="input-group">

                            <label>

                                Username

                            </label>

                            <input
                                v-model="username"
                                type="text"
                                placeholder="Username"
                                required
                            >

                        </div>

                        <div class="input-group">

                            <label>

                                Email

                            </label>

                            <input
                                v-model="email"
                                type="email"
                                placeholder="Email"
                                required
                            >

                        </div>

                    </div>

                    <!-- ROW -->

                    <div class="row">

                        <div class="input-group">

                            <label>

                                Phone

                            </label>

                            <input
                                v-model="phone"
                                type="text"
                                placeholder="Phone Number"
                                required
                            >

                        </div>

                        <div class="input-group">

                            <label>

                                Password

                            </label>

                            <div class="password-box">

                                <input
                                    v-model="password"
                                    :type="showPassword ? 'text' : 'password'"
                                    placeholder="Password"
                                    required
                                >

                                <button
                                    type="button"
                                    class="eye-btn"
                                    @click="togglePassword"
                                >

                                    <i
                                        :class="showPassword ? 'bi bi-eye-slash-fill' : 'bi bi-eye-fill'"
                                    ></i>

                                </button>

                            </div>

                        </div>

                    </div>

                    <!-- CONFIRM PASSWORD -->

                    <div class="input-group full">

                        <label>

                            Confirm Password

                        </label>

                        <div class="password-box">

                            <input
                                v-model="confirmPassword"
                                :type="showConfirmPassword ? 'text' : 'password'"
                                placeholder="Confirm Password"
                                required
                            >

                            <button
                                type="button"
                                class="eye-btn"
                                @click="toggleConfirmPassword"
                            >

                                <i
                                    :class="showConfirmPassword ? 'bi bi-eye-slash-fill' : 'bi bi-eye-fill'"
                                ></i>

                            </button>

                        </div>

                    </div>

                    <button
                        class="register-btn"
                        type="submit"
                    >

                        <span v-if="!loading">

                            Create Account

                        </span>

                        <span v-else>

                            Creating...

                        </span>

                    </button>

                </form>

                <div class="divider">

                    <span>OR</span>

                </div>

                <p class="login-text">

                    Already have an account?

                    <RouterLink to="/login">

                        Login

                    </RouterLink>

                </p>

            </div>

        </div>

    </div>

</div>

</template>

<script setup>

import { ref } from "vue";
import { RouterLink, useRouter } from "vue-router";
import api from "../api";
import registerImage from "../assets/images/hero.jpg";

const router = useRouter();

/* ==========================
        FORM DATA
========================== */

const fullname = ref("");
const username = ref("");
const email = ref("");
const phone = ref("");

const password = ref("");
const confirmPassword = ref("");

const loading = ref(false);

/* ==========================
        PASSWORD
========================== */

const showPassword = ref(false);
const showConfirmPassword = ref(false);

const togglePassword = () => {
    showPassword.value = !showPassword.value;
};

const toggleConfirmPassword = () => {
    showConfirmPassword.value = !showConfirmPassword.value;
};

/* ==========================
        VALIDATION
========================== */

const validateEmail = (email) => {

    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return regex.test(email);

};

const validatePhone = (phone) => {

    const regex = /^[6-9]\d{9}$/;

    return regex.test(phone);

};

/* ==========================
        REGISTER
========================== */

const register = async () => {

    if (
        !fullname.value ||
        !username.value ||
        !email.value ||
        !phone.value ||
        !password.value ||
        !confirmPassword.value
    ) {

        alert("Please fill all fields.");

        return;

    }

    if (!validateEmail(email.value)) {

        alert("Please enter a valid email.");

        return;

    }

    if (!validatePhone(phone.value)) {

        alert("Please enter a valid phone number.");

        return;

    }

    if (password.value.length < 6) {

        alert("Password should contain at least 6 characters.");

        return;

    }

    if (password.value !== confirmPassword.value) {

        alert("Passwords do not match.");

        return;

    }

    loading.value = true;

    try {

        const response = await api.post("/register", {

            name: fullname.value,
            username: username.value,
            email: email.value,
            phone: phone.value,
            password: password.value

        });

        alert(response.data.message);

        router.push("/login");

    }

    catch (error) {

        if (error.response) {

            alert(error.response.data.message);

        }

        else {

            alert("Registration Failed.");

        }

    }

    finally {

        loading.value = false;

    }

};

</script>

<style scoped>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:'Poppins',sans-serif;
}

.register-page{

    width:100vw;
    height:100vh;

    overflow:hidden;

    background:#EEF3EC;

    display:flex;
    justify-content:center;
    align-items:center;

}

.register-container{

    width:98vw;
    height:96vh;

    background:white;

    border-radius:22px;

    overflow:hidden;

    display:grid;

    grid-template-columns:48% 52%;

    box-shadow:0 15px 40px rgba(0,0,0,.12);

}

/*==========================
        LEFT PANEL
==========================*/

.left-panel{

    position:relative;

    overflow:hidden;

}

.bg-image{

    width:100%;
    height:100%;

    object-fit:cover;

}

.overlay{

    position:absolute;

    inset:0;

    background:rgba(32,55,40,.45);

}

.left-content{

    position:absolute;

    inset:0;

    display:flex;

    flex-direction:column;

    padding:45px;

    color:white;

}

.logo{

    display:flex;

    align-items:center;

    gap:14px;

    color:white;

    text-decoration:none;

    font-size:38px;

    font-weight:700;

}

.logo i{

    color:#F2D66B;

    font-size:34px;

}

.tagline{

    margin-top:18px;

    color:#F2D66B;

    letter-spacing:5px;

    font-size:13px;

}

.left-content h1{

    margin-top:45px;

    font-size:58px;

    line-height:1.12;

    font-weight:700;

}

.description{

    margin-top:24px;

    width:78%;

    line-height:1.8;

    font-size:20px;

}

.features{

    margin-top:auto;

}

.feature{

    display:flex;

    align-items:flex-start;

    gap:18px;

    margin-bottom:22px;

}

.feature i{

    width:54px;

    height:54px;

    border-radius:14px;

    background:rgba(255,255,255,.15);

    display:flex;

    justify-content:center;

    align-items:center;

    color:#F2D66B;

    font-size:22px;

}

.feature h4{

    font-size:22px;

    margin-bottom:4px;

}

.feature span{

    color:#ECECEC;

    font-size:15px;

}

/*==========================
        RIGHT PANEL
==========================*/

.right-panel{

    display:flex;

    justify-content:center;

    align-items:center;

    padding:35px 45px;

}

.register-box{

    width:100%;

    max-width:620px;

}

.register-box h2{

    color:#264D36;

    font-size:48px;

    margin-bottom:8px;

}

.subtitle{

    color:#666;

    margin-bottom:24px;

    font-size:17px;

}

form{

    width:100%;

}

.row{

    display:grid;

    grid-template-columns:1fr 1fr;

    gap:18px;

    margin-bottom:16px;

}

.input-group{

    display:flex;

    flex-direction:column;

}

.full{

    margin-bottom:16px;

}

.input-group label{

    margin-bottom:8px;

    font-weight:600;

    color:#264D36;

}

.input-group input{

    width:100%;

    height:52px;

    border:1px solid #D8D8D8;

    border-radius:12px;

    padding:0 16px;

    font-size:15px;

    outline:none;

    transition:.3s;

}

.input-group input:focus{

    border-color:#2E7D32;

    box-shadow:0 0 0 3px rgba(46,125,50,.15);

}

.password-box{

    position:relative;

    width:100%;

}

.eye-btn{

    position:absolute;

    right:16px;

    top:50%;

    transform:translateY(-50%);

    border:none;

    background:none;

    cursor:pointer;

    color:#777;

    font-size:18px;

}

.eye-btn:hover{

    color:#264D36;

}

/*====================================
            BUTTON
====================================*/

.register-btn{

    width:100%;

    height:54px;

    margin-top:10px;

    border:none;

    border-radius:12px;

    background:#264D36;

    color:white;

    font-size:16px;

    font-weight:600;

    cursor:pointer;

    transition:.3s;

}

.register-btn:hover{

    background:#1E402D;

    transform:translateY(-2px);

}

/*====================================
            DIVIDER
====================================*/

.divider{

    display:flex;

    align-items:center;

    margin:24px 0;

    color:#888;

    font-size:13px;

}

.divider::before,
.divider::after{

    content:"";

    flex:1;

    height:1px;

    background:#DDD;

}

.divider span{

    padding:0 14px;

}

/*====================================
            LOGIN
====================================*/

.login-text{

    text-align:center;

    color:#666;

    font-size:15px;

}

.login-text a{

    color:#2E7D32;

    font-weight:600;

    text-decoration:none;

}

.login-text a:hover{

    text-decoration:underline;

}

/*====================================
        RESPONSIVE
====================================*/

@media(max-width:1200px){

    .register-container{

        grid-template-columns:1fr;

        width:96vw;

        height:auto;

    }

    .left-panel{

        height:320px;

    }

    .right-panel{

        padding:35px;

    }

}

@media(max-width:768px){

    .register-page{

        overflow:auto;

        padding:12px;

    }

    .register-container{

        width:100%;

        height:auto;

        border-radius:18px;

    }

    .row{

        grid-template-columns:1fr;

        gap:14px;

    }

    .left-panel{

        height:260px;

    }

    .left-content{

        padding:28px;

    }

    .logo{

        font-size:30px;

    }

    .logo i{

        font-size:28px;

    }

    .left-content h1{

        font-size:36px;

        margin-top:20px;

    }

    .description{

        width:100%;

        font-size:15px;

    }

    .feature{

        margin-bottom:14px;

    }

    .feature i{

        width:42px;

        height:42px;

        font-size:18px;

    }

    .feature h4{

        font-size:16px;

    }

    .feature span{

        font-size:13px;

    }

    .register-box h2{

        font-size:34px;

    }

    .subtitle{

        font-size:14px;

    }

    .input-group input{

        height:48px;

    }

}

@media(max-width:480px){

    .register-box h2{

        font-size:28px;

    }

    .logo{

        font-size:26px;

    }

    .left-content h1{

        font-size:30px;

    }

    .description{

        font-size:14px;

    }

    .register-btn{

        height:48px;

    }

}

</style>