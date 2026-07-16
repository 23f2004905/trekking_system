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
      <div v-if="activeSection === 'treks'">
        <div class="welcome-card">
          <div>
            <h1>Welcome, {{ profile.name || "Trek Coordinator" }}</h1>
            <p>Manage your assigned treks, participants and status updates.</p>
          </div>

          <div class="today-box">
            <p>Have a great day!</p>
          </div>
        </div>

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
            <h3>{{ trek.name }}</h3>

            <p class="location">{{ trek.location }} · {{ trek.duration }}</p>

            <div class="status-row">
              <span>Status</span>

              <span
                :class="[
'status-badge',

trek.status==='Upcoming'
?'upcoming'

:trek.status==='Ongoing'
?'ongoing'

:'completed'

]"
              >{{trek.status}}</span>
            </div>

            <div class="progress-title">
              Progress
              {{
              trek.status==="Completed"
              ?100
              :trek.status==="Ongoing"
              ?50
              :0
              }}%
            </div>

            <div class="progress">
              <div
                class="progress-fill"
                :style="{

width:

trek.status==='Completed'

?'100%'

:trek.status==='Ongoing'

?'50%'

:'0%'

}"
              ></div>
            </div>

            <div v-if="trek.pending_status" class="pending-box">
              <strong>Status Update Requested</strong>

              <br />Requested:
              <b>{{ trek.pending_status }}</b>

              <br />Waiting for Admin Approval
            </div>

            <div class="occupancy">
              <span>Participants</span>

              <strong>
                {{ trek.participants }}
                /
                {{ trek.slots }}
              </strong>
            </div>

            <div class="progress">
              <div
                class="progress-fill"
                :style="{

width:(trek.participants/trek.slots*100)+'%'

}"
              ></div>
            </div>

            <div class="info-grid">
              <div>
                <h5>Available Slots</h5>

                <p>{{ trek.available_slots }}</p>
              </div>

              <div>
                <h5>Duration</h5>

                <p>{{ trek.duration }}</p>
              </div>
            </div>

            <div class="actions">
              <select
                v-model="trek.newStatus"
                @change="updateStatus(trek)"
                :disabled="trek.pending_status"
              >
                <option disabled value>Request Status Change</option>

                <option value="Ongoing">Ongoing</option>

                <option value="Completed">Completed</option>
              </select>

              <input
                type="number"
                v-model="trek.newSlots"
                placeholder="Update Slots"
                @blur="updateSlots(trek)"
              />

              <button @click="viewParticipants(trek)">View Participants</button>
            </div>

            <div v-if="trek.showParticipants" class="participants">
              <h5>Registered Participants</h5>

              <ul>
                <li v-for="p in trek.participantList" :key="p.id">
                  {{ p.user }}
                  -
                  {{ p.status }}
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
  return assignedTreks.value.filter(trek => trek.status === "Ongoing").length;
});

const completedTreks = computed(() => {
  return assignedTreks.value.filter(trek => trek.status === "Completed").length;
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
  background: #f5f7f4;
}

/* Sidebar */

.sidebar {
  width: 240px;
  background: #264d36;
  color: white;
  padding: 25px;
}

.logo {
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 35px;
}

.menu {
  list-style: none;
  padding: 0;
}

.menu li {
  padding: 14px;
  border-radius: 10px;
  cursor: pointer;
  margin-bottom: 10px;
  transition: 0.25s;
}

.menu li:hover,
.menu li.active {
  background: rgba(255, 255, 255, 0.15);
}

/* Main */

.main {
  flex: 1;
  padding: 35px;
}

/* Welcome */

.welcome-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #fff;
  padding: 25px 30px;
  border-radius: 18px;
  margin-bottom: 30px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.06);
}

.welcome-card h1 {
  margin: 0;
  color: #264d36;
}

.welcome-card p {
  margin-top: 8px;
  color: #666;
}

.today-box {
  text-align: right;
}

.today-box h3 {
  margin: 0;
  color: #264d36;
}

.today-box p {
  margin-top: 8px;
  color: #888;
}

/* Welcome Tags */

.welcome-tags {
  display: flex;
  gap: 10px;
  margin-top: 18px;
  flex-wrap: wrap;
}

.tag {
  background: #edf8ef;
  color: #2e5d3b;
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 13px;
  font-weight: 600;
}

/* Statistics */

.stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-box {
  background: white;
  border-radius: 15px;
  padding: 25px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.06);
}

.stat-box h3 {
  margin: 0;
  color: #264d36;
  font-size: 38px;
}

.stat-box span {
  color: #666;
}

/* Search */

.search-bar {
  margin-bottom: 25px;
}

.search-bar input {
  width: 100%;
  max-width: 420px;
  padding: 13px 18px;
  border-radius: 12px;
  border: 1px solid #ddd;
  outline: none;
}

/* Trek Cards */

.trek-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
  gap: 22px;
}

.trek-item {
  background: white;
  border-radius: 18px;
  padding: 22px;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
}

.trek-item h3 {
  margin-bottom: 10px;
  color: #264d36;
}

.location {
  color: #666;
  margin-bottom: 18px;
}

/* Status */

.status-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 15px 0;
  font-weight: 600;
}

.status-badge {
  padding: 6px 15px;
  border-radius: 20px;
  font-size: 13px;
}

.upcoming {
  background: #fff5d8;
  color: #a86a00;
}

.ongoing {
  background: #dff8e6;
  color: #0d6b3d;
}

.completed {
  background: #dcecff;
  color: #0a58ca;
}

/* Progress */

.progress-title {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  font-weight: 600;
  margin-top: 15px;
}

.progress {
  height: 10px;
  background: #ececec;
  border-radius: 20px;
  overflow: hidden;
  margin: 8px 0 18px;
}

.progress-fill {
  height: 100%;
  background: #2e7d32;
  transition: 0.3s;
}

/* Pending */

.pending-box {
  margin: 18px 0;
  padding: 12px;
  border-left: 5px solid orange;
  background: #fff8dc;
  border-radius: 10px;
  color: #8a5a00;
  font-size: 14px;
}

/* Occupancy */

.occupancy {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 600;
  margin-top: 12px;
}

/* Info */

.info-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
  margin: 18px 0;
}

.info-grid h5 {
  margin: 0;
  color: #777;
  font-size: 13px;
}

.info-grid p {
  margin: 5px 0 0;
  font-weight: 600;
  color: #222;
}

/* Actions */

.actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 20px;
}

.actions select,
.actions input {
  padding: 11px;
  border-radius: 10px;
  border: 1px solid #ddd;
}

.actions button {
  padding: 12px;
  background: #264d36;
  color: white;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  transition: 0.25s;
}

.actions button:hover {
  background: #1d3d2b;
}

.participants {
  margin-top: 18px;
  border-top: 1px solid #eee;
  padding-top: 18px;
}

.participants h5 {
  margin-bottom: 10px;
}

.participants ul {
  list-style: none;
  padding: 0;
}

.participants li {
  padding: 8px 0;
  border-bottom: 1px solid #f1f1f1;
  font-size: 14px;
}

/* Empty */

.empty {
  text-align: center;
  color: #888;
  padding: 40px;
}

/* Profile */

.sub {
  color: #666;
  margin-bottom: 20px;
}

.profile-card {
  max-width: 700px;
  background: white;
  padding: 28px;
  border-radius: 18px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.06);
}

.profile-row {
  display: flex;
  justify-content: space-between;
  padding: 16px 0;
  border-bottom: 1px solid #eee;
}

.profile-row:last-child {
  border: none;
}

.profile-row span {
  color: #666;
}

.profile-row strong {
  color: #222;
}

/* Responsive */

@media (max-width: 900px) {
  .sidebar {
    display: none;
  }

  .main {
    padding: 20px;
  }

  .welcome-card {
    flex-direction: column;
    align-items: flex-start;
    gap: 20px;
  }

  .stats {
    grid-template-columns: repeat(2, 1fr);
  }

  .trek-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 600px) {
  .stats {
    grid-template-columns: 1fr;
  }

  .info-grid {
    grid-template-columns: 1fr;
  }
}
</style>