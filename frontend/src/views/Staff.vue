<template>
  <div class="staff-page">
    <aside class="sidebar">
      <div class="logo">
        <i class="bi bi-signpost-2-fill"></i>
        <span>TrailScape Staff</span>
      </div>
      <ul class="menu">
        <li :class="{ active: activeSection === 'treks' }" @click="activeSection='treks'">My Treks</li>

        <li :class="{ active: activeSection === 'profile' }" @click="showProfile">My Profile</li>

        <li @click="logout">Logout</li>
      </ul>
    </aside>
    <main class="main">
      <!-- Treks Section -->
      <div v-if="activeSection === 'treks'">
        <h2>Staff Dashboard</h2>

        <p class="sub">Manage your assigned treks and participants</p>

        <div class="stats">

    <div class="stat-box">
        <h3>{{ assignedTreks.length }}</h3>
        <span>Assigned Treks</span>
    </div>

    <div class="stat-box">
        <h3>{{ totalParticipants }}</h3>
        <span>Total Participants</span>
    </div>

    <div class="stat-box">
        <h3>{{ ongoingTreks }}</h3>
        <span>Ongoing Treks</span>
    </div>

    <div class="stat-box">
        <h3>{{ completedTreks }}</h3>
        <span>Completed Treks</span>
    </div>

</div>

        <div class="search-bar">
          <input
            v-model="trekSearch"
            placeholder="Search by name, location or ID"
            @input="loadDashboard"
          />
        </div>

        <div v-if="assignedTreks.length === 0" class="empty">No treks assigned yet.</div>

        <div class="trek-grid">
          <div class="trek-item" v-for="trek in assignedTreks" :key="trek.id">
            <h4>{{ trek.name }}</h4>

            <p>{{ trek.location }} · {{ trek.duration }}</p>

            <p>
              Status:
              <strong>{{ trek.status }}</strong>
            </p>

            <p v-if="trek.pending_status" class="pending">
              Pending approval:
              {{ trek.pending_status }}
            </p>

            <p>
              Participants:
              {{ trek.participants }} / {{ trek.slots }}
            </p>

            <p>
              Available:
              {{ trek.available_slots }}
            </p>

            <div class="actions">
              <select v-model="trek.newStatus" @change="updateStatus(trek)">
                <option disabled value>Request status change</option>

                <option value="Ongoing">Ongoing</option>

                <option value="Completed">Completed</option>
              </select>

              <input
                type="number"
                v-model="trek.newSlots"
                placeholder="Update slots"
                @blur="updateSlots(trek)"
              />

              <button @click="viewParticipants(trek)">View Participants</button>
            </div>

            <div v-if="trek.showParticipants" class="participants">
              <h5>Registered Trekkers</h5>

              <ul>
                <li v-for="p in trek.participantList" :key="p.id">
                  {{ p.user }} - {{ p.status }}
                  ({{ p.date }})
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <!-- Profile Section -->
      <div v-else>
        <h2>My Profile</h2>

        <p class="sub">Staff Information</p>

        <div class="profile-card">
          <div class="profile-row">
            <span>Name</span>
            <strong>{{ profile.name }}</strong>
          </div>

          <div class="profile-row">
            <span>Email</span>
            <strong>{{ profile.email }}</strong>
          </div>

          <div class="profile-row">
            <span>Phone</span>
            <strong>{{ profile.phone }}</strong>
          </div>

          <div class="profile-row">
            <span>Gender</span>
            <strong>{{ profile.gender }}</strong>
          </div>

          <div class="profile-row">
            <span>Experience</span>
            <strong>{{ profile.experience }} Years</strong>
          </div>

          <div class="profile-row">
            <span>Qualification</span>
            <strong>{{ profile.qualification }}</strong>
          </div>

          <div class="profile-row">
            <span>Joining Date</span>
            <strong>{{ profile.joining_date }}</strong>
          </div>

          <div class="profile-row">
            <span>Address</span>
            <strong>{{ profile.address }}</strong>
          </div>

          <div class="profile-row">
            <span>Assigned Treks</span>
            <strong>{{ profile.assigned_treks }}</strong>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import { useRouter } from "vue-router";
import api, { logout as clearAuth } from "../api";

const router = useRouter();
const assignedTreks = ref([]);
const totalParticipants = computed(() => {

    return assignedTreks.value.reduce(
        (sum, trek) => sum + (trek.participants || 0),
        0
    );

});

const ongoingTreks = computed(() => {

    return assignedTreks.value.filter(
        trek => trek.status === "Ongoing"
    ).length;

});

const completedTreks = computed(() => {

    return assignedTreks.value.filter(
        trek => trek.status === "Completed"
    ).length;

});
const trekSearch = ref("");

const activeSection = ref("treks");

const profile = ref({
  name: "",
  email: "",
  phone: "",
  gender: "",
  experience: "",
  qualification: "",
  joining_date: "",
  address: "",
  assigned_treks: 0
});

const logout = () => {
  clearAuth();
  router.push("/login");
};

const loadDashboard = async () => {
  try {
    const params = {};

    if (trekSearch.value) {
      params.search = trekSearch.value;
    }

    const response = await api.get("/staff/dashboard", { params });

    assignedTreks.value = response.data.assigned_treks.map(t => ({
      ...t,
      newStatus: t.status,
      newSlots: t.slots,
      showParticipants: false,
      participantList: []
    }));
  } catch (error) {
    console.log(error);

    alert("Could not load staff dashboard");
  }
};

const showProfile = async () => {
  activeSection.value = "profile";

  try {
    const response = await api.get("/staff/profile");

    profile.value = response.data;
  } catch (error) {
    console.log(error);

    alert("Unable to load profile");
  }
};

const updateStatus = async trek => {
  try {
    const response = await api.put(`/staff/treks/${trek.id}/status`, {
      status: trek.newStatus
    });

    alert(response.data.message || "Status update submitted for approval");

    loadDashboard();
  } catch (error) {
    alert(error.response?.data?.message || "Update failed");
  }
};

const updateSlots = async trek => {
  try {
    await api.put(`/staff/treks/${trek.id}/slots`, {
      slots: trek.newSlots
    });

    trek.slots = trek.newSlots;

    alert("Slots updated");
  } catch (error) {
    alert(error.response?.data?.message || "Update failed");
  }
};

const viewParticipants = async trek => {
  try {
    const response = await api.get(`/staff/treks/${trek.id}/participants`);

    trek.participantList = response.data;

    trek.showParticipants = !trek.showParticipants;
  } catch (error) {
    alert("Could not load participants");
  }
};

onMounted(() => {
  loadDashboard();
});
</script>

<style scoped>
.staff-page {
  display: flex;
  min-height: 100vh;
  font-family: "Poppins", sans-serif;
}

.sidebar {
  width: 240px;
  background: #264d36;
  color: white;
  padding: 25px;
}

.logo {
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 30px;
}

.menu {
  list-style: none;
}

.menu li {
  padding: 12px;
  cursor: pointer;
  border-radius: 8px;
  margin-bottom: 8px;
}

.menu li.active,
.menu li:hover {
  background: rgba(255, 255, 255, 0.15);
}

.main {
  flex: 1;
  padding: 30px;
  background: #f5f7f4;
}

.sub {
  color: #666;
  margin-bottom: 20px;
}

.search-bar {
  margin-bottom: 20px;
}

.search-bar input {
  width: 100%;
  max-width: 400px;
  padding: 12px 16px;
  border: 1px solid #ddd;
  border-radius: 10px;
}

.pending {
  color: #ef6c00;
  font-weight: 600;
}

.stats{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
    gap:20px;
    margin-bottom:30px;
}

.stat-box{
    background:white;
    border-radius:14px;
    padding:25px;
    box-shadow:0 5px 18px rgba(0,0,0,.08);
}

.stat-box h3{
    font-size:36px;
    color:#264D36;
    margin-bottom:8px;
}

.stat-box span{
    color:#666;
    font-size:15px;
}

.trek-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
}

.trek-item {
  background: white;
  padding: 20px;
  border-radius: 14px;
  box-shadow: 0 3px 12px rgba(0, 0, 0, 0.06);
}

.actions {
  margin-top: 15px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.actions select,
.actions input {
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

.actions button {
  padding: 10px;
  background: #264d36;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.participants {
  margin-top: 15px;
  padding-top: 15px;
  border-top: 1px solid #eee;
}

.participants ul {
  list-style: none;
  padding: 0;
}

.participants li {
  padding: 6px 0;
  font-size: 14px;
}

.empty {
  color: #888;
  padding: 40px;
  text-align: center;
}

.profile-card {
  background: white;
  padding: 25px;
  border-radius: 16px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);
  max-width: 650px;
}

.profile-row {
  display: flex;
  justify-content: space-between;
  padding: 15px 0;
  border-bottom: 1px solid #eee;
}

.profile-row:last-child {
  border-bottom: none;
}

.profile-row span {
  color: #666;
}

.profile-row strong {
  color: #222;
  font-weight: 600;
}
</style>
