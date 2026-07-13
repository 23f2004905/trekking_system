<template>

<div class="staff-page">

    <!-- Header -->

    <div class="page-header">

        <button
        class="back-btn"
        @click="goBack">

            <i class="bi bi-arrow-left"></i>

            Dashboard

        </button>

        <h2>Add New Staff</h2>

    </div>

    <!-- Form Card -->

    <div class="staff-card">

        <h3>

            <i class="bi bi-person-plus-fill"></i>

            Staff Registration

        </h3>

        <p>
            Register a new trek guide or staff member.
        </p>

        <form>

            <!-- Row -->

            <div class="row">

                <div class="input-group">

                    <label>Full Name</label>

                    <input
                    v-model="name"
                    type="text"
                    placeholder="Enter full name">

                </div>

                <div class="input-group">

                    <label>Username</label>

                    <input
                    v-model="username"
                    type="text"
                    placeholder="Username">

                </div>

            </div>

            <!-- Row -->

            <div class="row">

                <div class="input-group">

                    <label>Email</label>

                    <input
                    v-model="email"
                    type="email"
                    placeholder="Email">

                </div>

                <div class="input-group">

                    <label>Phone</label>

                    <input
                    v-model="phone"
                    type="text"
                    placeholder="Phone">

                </div>

            </div>

            <!-- Row -->

            <div class="row">

                <div class="input-group">

                    <label>Gender</label>

                    <select v-model="gender">

                        <option value="">Select</option>

                        <option>Male</option>

                        <option>Female</option>

                        <option>Other</option>

                    </select>

                </div>

                <div class="input-group">

                    <label>Experience</label>

                    <input
                    v-model="experience"
                    type="number"
                    placeholder="Years">

                </div>

            </div>

            <!-- Row -->

            <div class="row">

                <div class="input-group">

                    <label>Qualification</label>

                    <input
                    v-model="qualification"
                    type="text"
                    placeholder="Qualification">

                </div>

                <div class="input-group">

                    <label>Salary</label>

                    <input
                    v-model="salary"
                    type="number"
                    placeholder="Salary">

                </div>

            </div>

            <!-- Row -->

            <div class="row">

                <div class="input-group">

                    <label>Role</label>

                    <select v-model="role">

                        <option>Trek Guide</option>

                        <option>Coordinator</option>

                        <option>Manager</option>

                    </select>

                </div>

                <div class="input-group">

                    <label>Joining Date</label>

                    <input
                    v-model="joiningDate"
                    type="date">

                </div>

            </div>

            <!-- Row -->

            <div class="row">

                <div class="password-box">
                    <input v-model="password" :type="showPassword ? 'text' : 'password'" placeholder="Password" class="custom-input">
                    <button type="button" class="eye-btn" @click="togglePassword">
                        <i :class="showPassword ? 'bi bi-eye-slash-fill' : 'bi bi-eye-fill'"></i>
                    </button>
                </div>

                <div class="password-box">
                    <input v-model="confirmPassword" :type="showConfirmPassword ? 'text' : 'password'" placeholder="Confirm Password" class="custom-input">

                    <button type="button" class="eye-btn" @click="toggleConfirmPassword">
                        <i :class="showConfirmPassword ? 'bi bi-eye-slash-fill'
        : 'bi bi-eye-fill'">

        </i>

    </button>

</div>

            </div>

            <!-- Address -->

            <div class="input-group">

                <label>Address</label>

                <textarea
                v-model="address"
                rows="3"
                placeholder="Enter address">

                </textarea>

            </div>

            <!-- Buttons -->

            <div class="buttons">

                <button
                type="button"
                class="cancel-btn"
                @click="goBack">

                    Cancel

                </button>

                <button
                class="save-btn"
                @click.prevent="addStaff">

                    Add Staff

                </button>

            </div>

        </form>

    </div>

</div>

</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../api";

const router = useRouter();

const name = ref("");
const username = ref("");
const email = ref("");
const phone = ref("");
const gender = ref("");
const experience = ref("");
const qualification = ref("");
const salary = ref("");
const role = ref("");
const joiningDate = ref("");
const address = ref("");
const password = ref("");
const confirmPassword = ref("");
const loading = ref(false);
const showPassword = ref(false);
const showConfirmPassword = ref(false);

const togglePassword = () => {
    showPassword.value = !showPassword.value;
};

const toggleConfirmPassword = () => {
    showConfirmPassword.value = !showConfirmPassword.value;
};

const goBack = () => {
    router.push("/admin");
};

const addStaff = async () => {

    if (
        !name.value ||
        !username.value ||
        !email.value ||
        !phone.value ||
        !gender.value ||
        !experience.value ||
        !qualification.value ||
        !salary.value ||
        !role.value ||
        !joiningDate.value ||
        !address.value ||
        !password.value ||
        !confirmPassword.value
    ) {

        alert("Please fill all fields.");

        return;

    }

    if (password.value !== confirmPassword.value) {

        alert("Passwords do not match.");

        return;

    }

    loading.value = true;

    try {

        const response = await api.post("/add_staff", {

                name: name.value,

                username: username.value,

                email: email.value,

                phone: phone.value,

                gender: gender.value,

                experience: experience.value,

                qualification: qualification.value,

                salary: salary.value,

                role: role.value,

                joining_date: joiningDate.value,

                address: address.value,

                password: password.value
        });

        alert(response.data.message);

        router.push("/admin");

    }

    catch (error) {

        console.log(error);

        if (error.response) {

            alert(error.response.data.message);

        }

        else {

            alert("Server Error");

        }

    }

    finally {

        loading.value = false;

    }

};
</script>