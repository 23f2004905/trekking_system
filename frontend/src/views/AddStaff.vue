<template>
<div class="page">

    <div class="top-bar">
        <button class="back-btn" @click="$router.push('/admin')">
            ← Back to Dashboard
        </button>
    </div>

    <div class="staff-card">

        <div class="header">
            <h1>Add New Staff</h1>
            <p>Register a new trek guide or staff member.</p>
        </div>

        <form @submit.prevent="addStaff">

            <div class="form-grid">

                <!-- Full Name -->
                <div class="form-group">
                    <label>Full Name</label>
                    <input
                        v-model="staff.name"
                        type="text"
                        placeholder="Enter full name"
                        required
                    >
                </div>

                <!-- Username -->
                <div class="form-group">
                    <label>Username</label>
                    <input
                        v-model="staff.username"
                        type="text"
                        placeholder="Choose username"
                        required
                    >
                </div>

                <!-- Email -->
                <div class="form-group">
                    <label>Email</label>
                    <input
                        v-model="staff.email"
                        type="email"
                        placeholder="Enter email"
                        required
                    >
                </div>

                <!-- Phone -->
                <div class="form-group">
                    <label>Phone Number</label>
                    <input
                        v-model="staff.phone"
                        type="text"
                        placeholder="Phone number"
                        required
                    >
                </div>

                <!-- Gender -->
                <div class="form-group">
                    <label>Gender</label>

                    <select v-model="staff.gender">

                        <option value="">Select Gender</option>
                        <option>Male</option>
                        <option>Female</option>
                        <option>Other</option>

                    </select>
                </div>

                <!-- Experience -->
                <div class="form-group">
                    <label>Experience</label>

                    <input
                        v-model="staff.experience"
                        type="number"
                        placeholder="Years of experience"
                    >
                </div>

                <!-- Qualification -->
                <div class="form-group">
                    <label>Qualification</label>

                    <input
                        v-model="staff.qualification"
                        type="text"
                        placeholder="Qualification"
                    >
                </div>

                <!-- Salary -->
                <div class="form-group">
                    <label>Salary</label>

                    <input
                        v-model="staff.salary"
                        type="number"
                        placeholder="Salary"
                    >
                </div>

                <!-- Role -->
                <div class="form-group">
                    <label>Role</label>

                    <select v-model="staff.role">

                        <option value="">Select Role</option>
                        <option>Trek Guide</option>
                        <option>Coordinator</option>
                        <option>Instructor</option>

                    </select>
                </div>

                <!-- Joining Date -->
                <div class="form-group">
                    <label>Joining Date</label>

                    <input
                        v-model="staff.joining_date"
                        type="date"
                    >
                </div>

                <!-- Password -->
                <div class="form-group">
                    <label>Password</label>

                    <input
                        v-model="staff.password"
                        type="password"
                        placeholder="Password"
                        required
                    >
                </div>

                <!-- Confirm Password -->
                <div class="form-group">
                    <label>Confirm Password</label>

                    <input
                        v-model="confirmPassword"
                        type="password"
                        placeholder="Confirm Password"
                        required
                    >
                </div>

            </div>

            <!-- Address -->

            <div class="form-group full-width">

                <label>Address</label>

                <textarea
                    v-model="staff.address"
                    rows="4"
                    placeholder="Enter address"
                ></textarea>

            </div>

            <div class="button-group">

                <button
                    type="button"
                    class="cancel-btn"
                    @click="$router.push('/admin')"
                >
                    Cancel
                </button>

                <button
                    type="submit"
                    class="submit-btn"
                >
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

const confirmPassword = ref("");

const staff = ref({
    name: "",
    username: "",
    email: "",
    phone: "",
    gender: "",
    experience: "",
    qualification: "",
    salary: "",
    role: "",
    joining_date: "",
    address: "",
    password: ""
});

const addStaff = async () => {

    if (staff.value.password !== confirmPassword.value) {
        alert("Passwords do not match.");
        return;
    }

    try {

        const response = await api.post("/add_staff", staff.value);

        alert(response.data.message || "Staff added successfully.");

        router.push("/admin");

    }

    catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Unable to add staff."
        );

    }

};
</script>

<style scoped>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
}

.page{
    min-height:100vh;
    background:#f4f7f4;
    padding:40px;
    font-family:'Poppins',sans-serif;
}

.top-bar{
    margin-bottom:25px;
}

.back-btn{
    background:#ffffff;
    border:none;
    padding:12px 20px;
    border-radius:10px;
    cursor:pointer;
    font-size:15px;
    font-weight:600;
    color:#264d36;
    box-shadow:0 4px 15px rgba(0,0,0,.08);
    transition:.3s;
}

.back-btn:hover{
    background:#264d36;
    color:white;
}

.staff-card{
    background:white;
    border-radius:20px;
    padding:40px;
    box-shadow:0 10px 35px rgba(0,0,0,.08);
}

.header{
    margin-bottom:35px;
}

.header h1{
    font-size:40px;
    color:#264d36;
    margin-bottom:8px;
    font-weight:700;
}

.header p{
    color:#666;
    font-size:17px;
}

.form-grid{
    display:grid;
    grid-template-columns:repeat(2,1fr);
    gap:22px;
}

.form-group{
    display:flex;
    flex-direction:column;
}

.form-group label{
    font-size:15px;
    font-weight:600;
    color:#264d36;
    margin-bottom:8px;
}

.form-group input,
.form-group select,
.form-group textarea{
    width:100%;
    padding:14px 18px;
    border:1px solid #d9d9d9;
    border-radius:12px;
    font-size:15px;
    transition:.25s;
    outline:none;
    background:white;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus{
    border-color:#264d36;
    box-shadow:0 0 0 4px rgba(38,77,54,.12);
}

textarea{
    resize:none;
}

.full-width{
    margin-top:25px;
}

.full-width textarea{
    min-height:120px;
}

.button-group{
    margin-top:35px;
    display:flex;
    justify-content:flex-end;
    gap:15px;
}

.cancel-btn{
    background:#ffffff;
    color:#264d36;
    border:2px solid #264d36;
    padding:14px 32px;
    border-radius:12px;
    font-size:16px;
    font-weight:600;
    cursor:pointer;
    transition:.3s;
}

.cancel-btn:hover{
    background:#264d36;
    color:#ffffff;
}

.submit-btn{
    background:#264d36;
    color:#ffffff;
    border:none;
    padding:14px 36px;
    border-radius:12px;
    font-size:16px;
    font-weight:600;
    cursor:pointer;
    transition:.3s;
    box-shadow:0 8px 18px rgba(38,77,54,.18);
}

.submit-btn:hover{
    background:#1d3b2a;
    transform:translateY(-2px);
}

.submit-btn:active{
    transform:translateY(0);
}

@media(max-width:900px){

    .page{
        padding:20px;
    }

    .staff-card{
        padding:25px;
    }

    .header h1{
        font-size:32px;
    }

    .form-grid{
        grid-template-columns:1fr;
        gap:18px;
    }

    .button-group{
        flex-direction:column;
    }

    .cancel-btn,
    .submit-btn{
        width:100%;
    }

}

</style>