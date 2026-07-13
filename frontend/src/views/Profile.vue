<template>
  <div class="profile-page">
    <!-- Sidebar -->

    <aside class="sidebar">
      <div class="logo">
        <i class="bi bi-signpost-2-fill"></i>
        <span>TrailScape</span>
      </div>

      <ul class="menu">
        <li @click="$router.push('/trekker')">
          <i class="bi bi-speedometer2"></i>
          Dashboard
        </li>

        <li @click="$router.push('/my_bookings')">
          <i class="bi bi-journal-check"></i>
          My Bookings
        </li>

        <li class="active">
          <i class="bi bi-person-circle"></i>
          My Profile
        </li>

        <li @click="logout">
          <i class="bi bi-box-arrow-right"></i>
          Logout
        </li>
      </ul>
    </aside>

    <!-- Main -->

    <main class="main">
      <h2>My Profile</h2>

      <p class="sub">View and update your personal information.</p>

      <div class="profile-card">
        <div class="profile-grid">
          <div class="form-group">
            <label>Full Name</label>

            <input v-model="profile.name" type="text" />
          </div>

          <div class="form-group">
            <label>Username</label>

            <input v-model="profile.username" type="text" disabled />
          </div>

          <div class="form-group">
            <label>Email</label>

            <input v-model="profile.email" type="email" disabled />
          </div>

          <div class="form-group">
            <label>Phone</label>

            <input v-model="profile.phone" type="text" />
          </div>

          <div class="form-group">
            <label>Date of Birth</label>

            <input v-model="profile.dob" type="date" />
          </div>

          <div class="form-group">
            <label>Gender</label>

            <select v-model="profile.gender">
              <option value>Select</option>
              <option>Male</option>
              <option>Female</option>
              <option>Other</option>
            </select>
          </div>

          <div class="form-group">
            <label>Qualification</label>

            <input v-model="profile.qualification" type="text" />
          </div>

          <div class="form-group">
            <label>Total Bookings</label>

            <input :value="profile.total_bookings" disabled />
          </div>
        </div>

        <div class="form-group">
          <label>Address</label>

          <textarea rows="4" v-model="profile.address"></textarea>
        </div>

        <div class="button-row">
          <button class="save-btn" @click="updateProfile">Update Profile</button>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api, { logout as clearAuth } from "../api";

const router = useRouter();

const profile = ref({
  name: "",

  username: "",

  email: "",

  phone: "",

  dob: "",

  gender: "",

  qualification: "",

  address: "",

  total_bookings: 0
});

/* ===========================
        LOGOUT
=========================== */

const logout = () => {
  clearAuth();

  router.push("/login");
};

/* ===========================
        LOAD PROFILE
=========================== */

const loadProfile = async () => {
  try {
    const response = await api.get("/profile");

    profile.value = response.data;
  } catch (error) {
    console.log(error);

    alert("Unable to load profile.");
  }
};

/* ===========================
        UPDATE PROFILE
=========================== */

const updateProfile = async () => {
  try {
    const response = await api.put("/profile", {
      name: profile.value.name,

      phone: profile.value.phone,

      dob: profile.value.dob,

      gender: profile.value.gender,

      qualification: profile.value.qualification,

      address: profile.value.address
    });

    alert(response.data.message);

    loadProfile();
  } catch (error) {
    alert(error.response?.data?.message || "Unable to update profile.");
  }
};

/* ===========================
        ON LOAD
=========================== */

onMounted(() => {
  loadProfile();
});
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  font-family: "Poppins", sans-serif;
}

/* ===========================
        PAGE
=========================== */

.profile-page {
  display: flex;
  min-height: 100vh;
  background: #f5f7f4;
}

/* ===========================
        SIDEBAR
=========================== */

.sidebar {
  width: 250px;
  background: #264d36;
  color: white;
  padding: 30px 22px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 45px;
}

.logo i {
  font-size: 28px;
  color: #f4d67a;
}

.menu {
  list-style: none;
}

.menu li {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 16px;
  margin-bottom: 10px;
  border-radius: 12px;
  cursor: pointer;
  transition: 0.3s;
  font-weight: 500;
}

.menu li.active,
.menu li:hover {
  background: rgba(255, 255, 255, 0.14);
}

.menu i {
  font-size: 18px;
}

/* ===========================
        MAIN
=========================== */

.main {
  flex: 1;
  padding: 35px;
}

.main h2 {
  color: #264d36;
  font-size: 34px;
}

.sub {
  color: #666;
  margin-top: 8px;
  margin-bottom: 30px;
}

/* ===========================
        PROFILE CARD
=========================== */

.profile-card {
  background: white;
  border-radius: 18px;
  padding: 30px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);
}

/* ===========================
        FORM GRID
=========================== */

.profile-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 22px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  margin-bottom: 8px;
  font-weight: 600;
  color: #264d36;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;

  border: 1px solid #ddd;

  border-radius: 10px;

  padding: 12px 14px;

  outline: none;

  font-size: 15px;

  background: white;

  transition: 0.3s;
}

.form-group textarea {
  resize: none;

  margin-top: 8px;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #264d36;

  box-shadow: 0 0 0 3px rgba(38, 77, 54, 0.1);
}

.form-group input:disabled {
  background: #f2f2f2;

  color: #666;
}

/* ===========================
        BUTTON
=========================== */

.button-row {
  margin-top: 30px;

  display: flex;

  justify-content: flex-end;
}

.save-btn {
  min-width: 180px;

  height: 48px;

  border: none;

  border-radius: 10px;

  background: #264d36;

  color: white;

  font-size: 16px;

  font-weight: 600;

  cursor: pointer;

  transition: 0.3s;
}

.save-btn:hover {
  background: #1b3525;

  transform: translateY(-2px);
}

/* ===========================
        RESPONSIVE
=========================== */

@media (max-width: 1100px) {
  .profile-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 900px) {
  .profile-page {
    flex-direction: column;
  }

  .sidebar {
    width: 100%;
  }

  .menu {
    display: flex;

    justify-content: space-around;

    flex-wrap: wrap;
  }

  .menu li {
    margin-bottom: 8px;
  }

  .main {
    padding: 20px;
  }
}

@media (max-width: 768px) {
  .profile-card {
    padding: 20px;
  }

  .button-row {
    justify-content: center;
  }

  .save-btn {
    width: 100%;
  }
}
</style>