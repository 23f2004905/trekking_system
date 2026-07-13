<template>
<div class="register-page">

    <div class="register-container">

        <!-- ================= LEFT FORM ================= -->

        <div class="form-panel">

            <div class="register-box">

                <h2>Create Account</h2>

                <p class="subtitle">
                    Join Trailscape and start your next adventure.
                </p>

                <form @submit.prevent="register">

                    <!-- Full Name -->

                    <div class="input-group">

                        <label>Full Name</label>

                        <input
                            v-model="fullname"
                            type="text"
                            class="custom-input"
                            placeholder="Enter your full name"
                            required
                        >

                    </div>

                    <!-- Username + Email -->

                    <div class="row">

                        <div class="input-group">

                            <label>Username</label>

                            <input
                                v-model="username"
                                type="text"
                                class="custom-input"
                                placeholder="Username"
                                required
                            >

                        </div>

                        <div class="input-group">

                            <label>Email</label>

                            <input
                                v-model="email"
                                type="email"
                                class="custom-input"
                                placeholder="Email"
                                required
                            >

                        </div>

                    </div>

                    <!-- Phone + DOB -->

                    <div class="row">

                        <div class="input-group">

                            <label>Phone</label>

                            <input
                                v-model="phone"
                                type="text"
                                class="custom-input"
                                placeholder="Phone Number"
                                required
                            >

                        </div>

                        <div class="input-group">

                            <label>Date of Birth</label>

                            <input
                                v-model="dob"
                                type="date"
                                class="custom-input"
                                required
                            >

                        </div>

                    </div>

                    <!-- Gender + Qualification -->

                    <div class="row">

                        <div class="input-group">

                            <label>Gender</label>

                            <select
                                v-model="gender"
                                class="custom-input"
                                required
                            >

                                <option disabled value="">
                                    Select Gender
                                </option>

                                <option>Male</option>
                                <option>Female</option>
                                <option>Other</option>

                            </select>

                        </div>

                        <div class="input-group">

                            <label>Qualification</label>

                            <input
                                v-model="qualification"
                                type="text"
                                class="custom-input"
                                placeholder="Qualification"
                                required
                            >

                        </div>

                    </div>

                    <!-- Address -->

                    <div class="input-group">

                        <label>Address</label>

                        <input
                            v-model="address"
                            type="text"
                            class="custom-input"
                            placeholder="Enter your address"
                            required
                        >

                    </div>

                    <!-- Password + Confirm Password -->

                    <div class="row">

                        <div class="input-group">

                            <label>Password</label>

                            <div class="password-box">

                                <input
                                    v-model="password"
                                    :type="showPassword ? 'text' : 'password'"
                                    class="custom-input"
                                    placeholder="Password"
                                    required
                                >

                                <button
                                    type="button"
                                    class="eye-btn"
                                    @click="togglePassword"
                                >

                                    <i
                                        :class="showPassword
                                        ? 'bi bi-eye-slash-fill'
                                        : 'bi bi-eye-fill'"
                                    ></i>

                                </button>

                            </div>

                        </div>

                        <div class="input-group">

                            <label>Confirm Password</label>

                            <div class="password-box">

                                <input
                                    v-model="confirmPassword"
                                    :type="showConfirmPassword ? 'text' : 'password'"
                                    class="custom-input"
                                    placeholder="Confirm Password"
                                    required
                                >

                                <button
                                    type="button"
                                    class="eye-btn"
                                    @click="toggleConfirmPassword"
                                >

                                    <i
                                        :class="showConfirmPassword
                                        ? 'bi bi-eye-slash-fill'
                                        : 'bi bi-eye-fill'"
                                    ></i>

                                </button>

                            </div>

                        </div>

                    </div>

                    <!-- Register Button -->

                    <button
                        class="register-btn"
                        type="submit"
                    >

                        <span v-if="!loading">
                            Create Account
                        </span>

                        <span v-else>
                            Creating Account...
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

        <!-- ================= RIGHT PANEL ================= -->

        <div class="image-panel">

            <img
                :src="registerImage"
                class="background-image"
                alt="Trailscape"
            >

            <div class="overlay"></div>

            <div class="image-content">

                <RouterLink
                    to="/"
                    class="brand"
                >

                    <i class="bi bi-signpost-2-fill"></i>

                    Trailscape

                </RouterLink>

                <span class="tagline">
                    EXPLORE • DISCOVER • BELONG
                </span>

                <h1>
                    Adventure Begins Here.
                </h1>

                <p>

                    Discover breathtaking trekking destinations,
                    connect with passionate trekkers,
                    and create unforgettable memories with Trailscape.

                </p>

                <div class="feature-list">

                    <div class="feature">

                        <i class="bi bi-tree-fill"></i>

                        <span>Beautiful Trails</span>

                    </div>

                    <div class="feature">

                        <i class="bi bi-shield-check"></i>

                        <span>Safe Adventures</span>

                    </div>

                    <div class="feature">

                        <i class="bi bi-people-fill"></i>

                        <span>Community Driven</span>

                    </div>

                </div>

            </div>

        </div>

    </div>

</div>
</template>

<script setup>

import { ref } from "vue";
import { RouterLink, useRouter } from "vue-router";
import registerImage from "../assets/images/hero.jpg";
import api from "../api";

const router = useRouter();

/* ==========================
        FORM DATA
========================== */

const fullname = ref("");
const username = ref("");
const email = ref("");
const phone = ref("");
const dob = ref("");
const gender = ref("");
const qualification = ref("");
const address = ref("");

const password = ref("");
const confirmPassword = ref("");

/* ==========================
      PASSWORD TOGGLE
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
        LOADING
========================== */

const loading = ref(false);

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
        !dob.value ||
        !gender.value ||
        !qualification.value ||
        !address.value ||
        !password.value ||
        !confirmPassword.value
    ) {
        alert("Please fill all the fields.");
        return;
    }

    if (!validateEmail(email.value)) {
        alert("Please enter a valid email address.");
        return;
    }

    if (!validatePhone(phone.value)) {
        alert("Please enter a valid 10-digit phone number.");
        return;
    }

    if (password.value.length < 6) {
        alert("Password must contain at least 6 characters.");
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
            dob: dob.value,
            gender: gender.value,
            qualification: qualification.value,
            address: address.value,
            password: password.value

        });

        alert(response.data.message || "Registration Successful!");

        router.push("/login");

    }

    catch (error) {

        if (error.response && error.response.data.message) {

            alert(error.response.data.message);

        } else {

            alert("Registration failed. Please try again.");

        }

        console.error(error);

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

a{
    text-decoration:none;
}

.register-page{

    width:100%;
    min-height:100vh;

    display:flex;
    justify-content:center;
    align-items:center;

    background:#F5F7F2;

    padding:18px;

}

/* ===================================
            MAIN CONTAINER
=================================== */

.register-container{

    width:1400px;
    max-width:100%;

    height:95vh;

    background:#fff;

    border-radius:28px;

    overflow:hidden;

    display:grid;

    grid-template-columns:55% 45%;

    box-shadow:0 18px 45px rgba(0,0,0,.12);

}

/* ===================================
            LEFT PANEL
=================================== */

.form-panel{

    display:flex;
    justify-content:center;
    align-items:center;

    padding:20px 42px;

    overflow:hidden;

}

.register-box{

    width:100%;
    max-width:620px;

}

.register-box h2{

    font-size:36px;

    font-weight:700;

    color:#264D36;

    margin-bottom:4px;

}

.subtitle{

    color:#777;

    font-size:14px;

    margin-bottom:16px;

}

/* ===================================
                ROW
=================================== */

.row{

    display:grid;

    grid-template-columns:1fr 1fr;

    gap:14px;

}

/* ===================================
            INPUT GROUP
=================================== */

.input-group{

    margin-bottom:10px;

}

.input-group label{

    display:block;

    margin-bottom:5px;

    color:#264D36;

    font-size:14px;

    font-weight:600;

}

.custom-input{

    width:100%;

    height:44px;

    border:1px solid #d6d6d6;

    border-radius:12px;

    padding:0 14px;

    font-size:14px;

    outline:none;

    transition:.3s;

    background:#fff;

}

.custom-input:focus{

    border-color:#2E7D32;

    box-shadow:0 0 0 3px rgba(46,125,50,.12);

}

select.custom-input{

    cursor:pointer;

}

/* ===================================
        PASSWORD FIELD
=================================== */

.password-box{

    position:relative;

}

.eye-btn{

    position:absolute;

    top:50%;

    right:14px;

    transform:translateY(-50%);

    border:none;

    background:none;

    cursor:pointer;

    color:#666;

    font-size:18px;

}

/* ===================================
            BUTTON
=================================== */

.register-btn{

    width:100%;

    height:46px;

    border:none;

    border-radius:12px;

    background:#264D36;

    color:#fff;

    font-size:16px;

    font-weight:600;

    cursor:pointer;

    margin-top:8px;

    transition:.3s;

}

.register-btn:hover{

    background:#1F402C;

    transform:translateY(-2px);

}

/* ===================================
            DIVIDER
=================================== */

.divider{

    margin:14px 0;

    display:flex;

    align-items:center;

    gap:12px;

    color:#777;

    font-size:13px;

}

.divider::before,
.divider::after{

    content:"";

    flex:1;

    height:1px;

    background:#ddd;

}

/* ===================================
            LOGIN TEXT
=================================== */

.login-text{

    text-align:center;

    font-size:14px;

    color:#666;

}

.login-text a{

    color:#2E7D32;

    font-weight:600;

}

.login-text a:hover{

    text-decoration:underline;

}

/* ===================================
            RIGHT IMAGE PANEL
=================================== */

.image-panel{

    position:relative;

    width:100%;
    height:100%;

}

.background-image{

    width:100%;
    height:100%;

    object-fit:cover;

}

.overlay{

    position:absolute;
    inset:0;

    background:linear-gradient(
        to bottom,
        rgba(22,50,33,.45),
        rgba(22,50,33,.75)
    );

}

.image-content{

    position:absolute;
    inset:0;

    padding:45px;

    display:flex;
    flex-direction:column;

    color:#fff;

}

.brand{

    display:flex;
    align-items:center;
    gap:10px;

    color:#fff;

    font-size:32px;
    font-weight:700;

}

.brand i{

    color:#E6C15A;

    font-size:30px;

}

.tagline{

    margin-top:18px;

    font-size:12px;

    letter-spacing:4px;

    color:#F5D989;

}

.image-content h1{

    margin-top:35px;

    font-size:48px;

    line-height:1.2;

    font-weight:700;

}

.image-content p{

    margin-top:18px;

    font-size:16px;

    line-height:1.8;

    color:#ECECEC;

    max-width:450px;

}

/* ===================================
            FEATURES
=================================== */

.feature-list{

    margin-top:auto;

}

.feature{

    display:flex;

    align-items:center;

    gap:16px;

    margin-bottom:16px;

}

.feature i{

    width:50px;

    height:50px;

    display:flex;

    justify-content:center;

    align-items:center;

    border-radius:14px;

    background:rgba(255,255,255,.15);

    backdrop-filter:blur(10px);

    color:#F4D67A;

    font-size:20px;

}

.feature span{

    font-size:17px;

    font-weight:500;

}

/* ===================================
        RESPONSIVE
=================================== */

@media (max-width:1200px){

    .register-container{

        grid-template-columns:1fr;

        height:auto;

    }

    .image-panel{

        height:360px;

        order:-1;

    }

    .form-panel{

        padding:30px;

    }

}

@media (max-width:768px){

    .register-page{

        padding:10px;

    }

    .register-container{

        border-radius:20px;

    }

    .row{

        grid-template-columns:1fr;

        gap:0;

    }

    .form-panel{

        padding:20px;

    }

    .register-box h2{

        font-size:30px;

    }

    .subtitle{

        margin-bottom:12px;

    }

    .image-content{

        padding:25px;

    }

    .image-content h1{

        font-size:34px;

        margin-top:20px;

    }

    .image-content p{

        font-size:14px;

    }

    .feature{

        margin-bottom:12px;

    }

    .feature i{

        width:42px;

        height:42px;

        font-size:18px;

    }

    .feature span{

        font-size:15px;

    }

}

@media (max-width:480px){

    .register-box h2{

        font-size:26px;

    }

    .brand{

        font-size:26px;

    }

    .brand i{

        font-size:24px;

    }

    .image-content h1{

        font-size:28px;

    }

    .custom-input{

        height:42px;

        font-size:13px;

    }

    .register-btn{

        height:44px;

        font-size:15px;

    }

}

</style>