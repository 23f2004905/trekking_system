<template>
  <div class="login-page">
    <div class="login-container">
      <div class="left-panel">
        <img :src="loginImage" class="background-image" alt="Trailscape" />
        <div class="overlay"></div>

        <div class="left-content">
          <RouterLink to="/" class="brand">
            <i class="bi bi-signpost-2-fill"></i>
            TrailScape
          </RouterLink>

          <span class="tagline">EXPLORE • DISCOVER • BELONG</span>

          <h1>Your next adventure starts here.</h1>

          <p>
            Join thousands of explorers discovering
            breathtaking trekking destinations.
          </p>

          <div class="feature-list">
            <div class="feature">
              <i class="bi bi-tree-fill"></i>
              <div>
                <h4>Curated Treks</h4>
                <span>Handpicked treks for every level of explorer.</span>
              </div>
            </div>

            <div class="feature">
              <i class="bi bi-shield-check"></i>
              <div>
                <h4>Safe & Secure</h4>
                <span>Experienced trek leaders and safety protocols.</span>
              </div>
            </div>

            <div class="feature">
              <i class="bi bi-people-fill"></i>
              <div>
                <h4>Community</h4>
                <span>Connect with fellow trekkers and share experiences.</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="right-panel">
        <div class="login-box">
          <h2>Welcome Back!</h2>
          <p>Login to continue your adventure with TrailScape.</p>

          <form @submit.prevent="login">
            <div class="input-group">
              <label>Username</label>
              <input v-model="username" type="text" placeholder="Enter username" required />
            </div>

            <div class="input-group">
              <label>Password</label>

              <div class="password-box">
                <input
                  v-model="password"
                  :type="showPassword ? 'text' : 'password'"
                  placeholder="Enter your password"
                  required
                />

                <button type="button" class="eye-btn" @click="togglePassword">
                  <i :class="showPassword ? 'bi bi-eye-slash-fill' : 'bi bi-eye-fill'"></i>
                </button>
              </div>
            </div>

            <div class="options">
              <label>
                <input type="checkbox" v-model="rememberMe" />
                Remember Me
              </label>

              <a href="#">Forgot Password?</a>
            </div>
            <button class="login-btn" @click.prevent="login">
              <span v-if="!loading">Login</span>
              <span v-else>Logging in...</span>
            </button>
          </form>

          <div class="divider">
            <span>OR</span>
          </div>

          <RouterLink to="/register" class="register-link">Create a New Account</RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { RouterLink } from "vue-router";
import loginImage from "../assets/images/login-bg.jpg";
import api, { saveLogin } from "../api";

import { useRouter } from "vue-router";

const router = useRouter();

const username = ref("");
const password = ref("");
const rememberMe = ref(false);
const showPassword = ref(false);
const loading = ref(false);
const togglePassword = () => {
  showPassword.value = !showPassword.value;
};

const login = async () => {
  if (!username.value || !password.value) {
    alert("Please fill all fields.");

    return;
  }

  loading.value = true;

  try {
    const response = await api.post("/login", {
      username: username.value,
      password: password.value
    });

    saveLogin(response.data);

    alert("Login Successful");

    const role = response.data.user.role;

    if (role === "admin") {
      router.push("/admin");
    } else if (role === "staff") {
      router.push("/staff");
    } else {
      router.push("/dashboard");
    }
  } catch (error) {
    alert("Invalid Username or Password");

    console.log(error);
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: "Poppins", sans-serif;
  background: #f8f8f4;
}

a {
  text-decoration: none;
}

.login-page {
  width: 100%;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 12px;
  overflow: hidden;
  background: #f8f8f4;
}

.login-container {
  width: 1400px;
  max-width: 100%;
  min-height: 850px;
  background: white;
  border-radius: 30px;
  overflow: hidden;
  display: grid;
  grid-template-columns: 45% 55%;
  box-shadow: 0 25px 60px rgba(0, 0, 0, 0.12);
}

.left-panel {
  position: relative;
}

.background-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.overlay {
  position: absolute;
  inset: 0;
  background: rgba(24, 53, 38, 0.55);
}

.left-content {
  position: absolute;
  inset: 0;
  color: white;
  padding: 60px 45px 35px;
  display: flex;
  flex-direction: column;
}

.brand {
  font-size: 34px;
  color: white;
  font-weight: 700;
}

.brand i {
  color: #d6b25e;
  margin-right: 8px;
}

.tagline {
  margin-top: 20px;
  color: #f2de9a;
  letter-spacing: 3px;
  font-size: 13px;
}

.left-content h1 {
  margin-top: 28px;
  font-size: 42px;
  line-height: 1.15;
  font-weight: 700;
}

.left-content p {
  margin-top: 25px;
  font-size: 18px;
  line-height: 1.8;
  color: #ececec;
}

.feature-list {
  margin-top: auto;
}

.feature {
  display: flex;
  align-items: center;
  gap: 20px;
  margin-bottom: 18px;
}

.feature i {
  width: 52px;
  height: 52px;
  display: flex;
  justify-content: center;
  align-items: center;
  background: rgba(255, 255, 255, 0.18);
  border-radius: 18px;
  font-size: 22px;
  color: #f2de9a;
  backdrop-filter: blur(12px);
}

.feature h4 {
  margin-bottom: 6px;
}

.feature span {
  color: #ececec;
  font-size: 14px;
}

.right-panel {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 40px 50px;
}

.login-box {
  width: 100%;
  max-width: 480px;
}

.login-box h2 {
  font-size: 40px;
  margin-bottom: 8px;
  color: #264d36;
}

.login-box p {
  margin-top: 10px;
  color: #777;
}

.input-group {
  margin-top: 18px;
}

.input-group label {
  display: block;
  margin-bottom: 10px;
  font-weight: 600;
  color: #35523f;
}

.input-group input,
.password-box input {
  width: 100%;
  height: 56px;
  padding: 0 18px;
  border: 1px solid #d8d8d8;
  border-radius: 14px;
  font-size: 16px;
  transition: 0.3s;
}

.input-group input:focus,
.password-box input:focus {
  border-color: #2e7d32;
  background: white;
  box-shadow: 0 0 0 4px rgba(46, 125, 50, 0.12);
}

.password-box {
  position: relative;
  width: 100%;
}

.eye-btn {
  position: absolute;
  top: 50%;
  right: 18px;
  transform: translateY(-50%);
  border: none;
  background: none;
  cursor: pointer;
  color: #777;
  font-size: 20px;
}

.options {
  margin-top: 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.options a {
  color: #2e7d32;
  font-weight: 600;
}

.options label {
  color: #666;
}

.login-btn {
  width: 100%;
  margin-top: 22px;
  height: 52px;
  border: none;
  border-radius: 15px;
  background: #264d36;
  color: white;
  font-size: 18px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.35s;
}

.login-btn:hover {
  background: #1e3d2b;
  transform: translateY(-3px);
}

.divider {
  margin: 18px 0;
  text-align: center;
  position: relative;
}

.divider::before {
  content: "";
  position: absolute;
  left: 0;
  top: 50%;
  width: 45%;
  height: 1px;
  background: #ddd;
}

.divider::after {
  content: "";
  position: absolute;
  right: 0;
  top: 50%;
  width: 45%;
  height: 1px;
  background: #ddd;
}

.divider span {
  background: white;
  padding: 0 15px;
  color: #777;
}

.register-link {
  width: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  height: 50px;
  border: 2px solid #264d36;
  border-radius: 15px;
  color: #264d36;
  font-weight: 600;
  transition: 0.35s;
}

.register-link:hover {
  background: #264d36;
  color: white;
}

@media (max-width: 992px) {
  .login-container {
    grid-template-columns: 1fr;
  }

  .left-panel {
    height: 420px;
  }

  .left-content {
    padding: 35px;
  }

  .left-content h1 {
    font-size: 42px;
  }

  .right-panel {
    padding: 40px 25px;
  }
}

@media (max-width: 576px) {
  .login-page {
    padding: 15px;
  }

  .login-container {
    border-radius: 20px;
  }

  .login-box h2 {
    font-size: 34px;
  }

  .left-content h1 {
    font-size: 34px;
  }
}
</style>
