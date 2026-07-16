<template>
  <div class="admin-page">
    <aside class="sidebar">
      <div class="logo">
        <i class="bi bi-signpost-2-fill"></i>
        <span>Trailscape</span>
      </div>
      <ul class="sidebar-menu">
        <li :class="{ active: activeTab === 'dashboard' }" @click="activeTab = 'dashboard'">
          <i class="bi bi-speedometer2"></i>
          Dashboard
        </li>
        <li :class="{ active: activeTab === 'treks' }" @click="switchTab('treks')">
          <i class="bi bi-tree"></i>
          Trek Manage
        </li>
        <li :class="{ active: activeTab === 'staff' }" @click="switchTab('staff')">
          <i class="bi bi-person-badge"></i>
          Staff Manage
        </li>
        <li :class="{ active: activeTab === 'users' }" @click="switchTab('users')">
          <i class="bi bi-people"></i>
          User Manage
        </li>
        <li :class="{ active: activeTab === 'bookings' }" @click="switchTab('bookings')">
          <i class="bi bi-calendar-check"></i>
          Booking History
        </li>
        <li class="logout" @click="logout">
          <i class="bi bi-box-arrow-right"></i>
          Logout
        </li>
      </ul>
    </aside>

    <main class="main-content">
      <nav class="top-navbar">
        <h2>{{ pageTitle }}</h2>
        <div class="top-right">
          <div class="admin-profile">
            <i class="bi bi-person-circle"></i>
            <span>Admin</span>
          </div>
        </div>
      </nav>

      <!-- DASHBOARD TAB -->
      <div v-if="activeTab === 'dashboard'">
        <section class="welcome-banner">
          <div>
            <h1>Welcome Back 👋</h1>
            <p>Manage treks, staff, users and bookings from one dashboard.</p>
          </div>
          <button class="add-btn" @click="goToAddTrek">
            <i class="bi bi-plus-circle"></i>
            Add Trek
          </button>
        </section>

        <section class="stats-grid">
          <div class="stat-card clickable" @click="switchTab('treks')">
            <i class="bi bi-tree-fill"></i>
            <h2>{{ stats.totalTreks }}</h2>
            <span>Total Treks</span>
          </div>
          <div class="stat-card clickable" @click="switchTab('staff')">
            <i class="bi bi-person-badge-fill"></i>
            <h2>{{ stats.totalStaff }}</h2>
            <span>Trek Staff</span>
          </div>
          <div class="stat-card clickable" @click="switchTab('users')">
            <i class="bi bi-people-fill"></i>
            <h2>{{ stats.totalUsers }}</h2>
            <span>Users</span>
          </div>
          <div class="stat-card clickable" @click="switchTab('bookings')">
            <i class="bi bi-calendar2-check-fill"></i>
            <h2>{{ stats.totalBookings }}</h2>
            <span>Bookings</span>
          </div>
        </section>

        <section class="panel">
          <h3>Recent Bookings</h3>
          <table class="data-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>User</th>
                <th>Trek</th>
                <th>Date</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="b in recentBookings" :key="b.id">
                <td>#{{ b.id }}</td>
                <td>{{ b.user }}</td>
                <td>{{ b.trek }}</td>
                <td>{{ b.booking_date }}</td>
                <td>
                  <span class="status" :class="b.status.toLowerCase()">{{ b.status }}</span>
                </td>
              </tr>
            </tbody>
          </table>
        </section>

        <section class="bottom-grid">
          <div class="panel">
            <h3>Popular Treks</h3>
            <div class="trek-card" v-for="trek in popularTreks" :key="trek.name">
              <h4>{{ trek.name }}</h4>
              <small>{{ trek.bookings }} Bookings</small>
            </div>
          </div>
          <div class="panel">
            <h3>Quick Actions</h3>
            <button class="action-btn" @click="switchTab('treks')">
              <i class="bi bi-tree-fill"></i> Trek Manage
            </button>
            <button class="action-btn" @click="switchTab('staff')">
              <i class="bi bi-person-badge-fill"></i> Staff Manage
            </button>
            <button class="action-btn" @click="switchTab('users')">
              <i class="bi bi-people-fill"></i> User Manage
            </button>
            <button class="action-btn" @click="switchTab('bookings')">
              <i class="bi bi-calendar-check"></i> Booking History
            </button>
          </div>
        </section>

        <section class="reports-panel">
          <div class="panel">
            <div class="report-header">
              <div>
                <h3>Reports & Exports</h3>
                <p>Download system reports in CSV format.</p>
              </div>

              <i class="bi bi-download"></i>
            </div>

            <div class="report-grid">
              <button class="report-btn" @click="exportTreks">
                <i class="bi bi-tree-fill"></i>
                <span>Treks</span>
              </button>

              <button class="report-btn" @click="exportStaff">
                <i class="bi bi-person-badge-fill"></i>
                <span>Staff</span>
              </button>

              <button class="report-btn" @click="exportUsers">
                <i class="bi bi-people-fill"></i>
                <span>Users</span>
              </button>

              <button class="report-btn" @click="exportBookings">
                <i class="bi bi-calendar-check-fill"></i>
                <span>Bookings</span>
              </button>
            </div>
          </div>
        </section>
      </div>

      <!-- TREK MANAGE -->
      <div v-if="activeTab === 'treks'">
        <div class="tab-header">
          <div>
            <p class="tab-desc">Create, edit, remove treks and assign trek staff.</p>
          </div>
          <button class="add-btn" @click="goToAddTrek">+ Add Trek</button>
        </div>

        <div class="search-bar">
          <input
            v-model="trekSearch"
            placeholder="Search by name, location or ID"
            @input="loadTreks"
          />
        </div>

        <section class="panel">
          <table class="data-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Location</th>
                <th>Start</th>
                <th>Duration</th>
                <th>Slots</th>
                <th>Status</th>
                <th>Pending</th>
                <th>Staff</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="trekList.length === 0">
                <td colspan="10" class="empty-row">No treks found. Add a new trek to get started.</td>
              </tr>
              <tr v-for="trek in trekList" :key="trek.id">
                <td>#{{ trek.id }}</td>
                <td>{{ trek.name }}</td>
                <td>{{ trek.location }}</td>
                <td>{{ trek.start_date || 'N/A' }}</td>
                <td>{{ trek.duration }}</td>
                <td>{{ trek.available_slots }}/{{ trek.slots }}</td>
                <td>{{ trek.status }}</td>
                <td>
                  <span v-if="trek.pending_status" class="pending-tag">{{ trek.pending_status }}</span>
                  <span v-else>-</span>
                </td>
                <td>{{ trek.coordinator_name || 'Not assigned' }}</td>
                <td class="actions-cell">
                  <button
                    v-if="trek.pending_status"
                    class="sm-btn"
                    @click="approveStatus(trek.id)"
                  >Approve</button>
                  <button
                    v-if="trek.pending_status"
                    class="sm-btn warn"
                    @click="rejectStatus(trek.id)"
                  >Reject</button>
                  <button class="sm-btn" @click="startEditTrek(trek)">Edit</button>
                  <button class="sm-btn danger" @click="deleteTrek(trek.id)">Delete</button>
                </td>
              </tr>
            </tbody>
          </table>
        </section>

        <!-- edit trek form -->
        <section class="panel" v-if="editingTrek">
          <h3>Edit Trek #{{ editingTrek.id }}</h3>
          <div class="edit-form">
            <input v-model="editingTrek.name" placeholder="Trek name" />
            <input v-model="editingTrek.location" placeholder="Location" />
            <input v-model="editingTrek.start_date" type="date" placeholder="Start date" />
            <input v-model="editingTrek.end_date" type="date" placeholder="End date" />
            <input v-model="editingTrek.duration" placeholder="Duration" />
            <input v-model="editingTrek.slots" type="number" min="1" placeholder="Slots" />
            <select v-model="editingTrek.difficulty">
              <option value>Difficulty</option>
              <option>Easy</option>
              <option>Moderate</option>
              <option>Hard</option>
            </select>
            <select v-model="editingTrek.status">
              <option>Upcoming</option>
              <option>Open</option>
              <option>Closed</option>
              <option>Ongoing</option>
              <option>Completed</option>
            </select>
            <select v-model="editingTrek.coordinator_id">
              <option value>Assign Staff</option>
              <option v-for="s in staffList" :key="s.user_id" :value="s.user_id">{{ s.name }}</option>
            </select>
            <div class="edit-btns">
              <button class="save-btn" @click="saveTrek">Save Changes</button>
              <button class="cancel-btn" @click="editingTrek = null">Cancel</button>
            </div>
          </div>
        </section>
      </div>

      <!-- STAFF MANAGE -->
      <div v-if="activeTab === 'staff'">
        <div class="tab-header">
          <div>
            <p class="tab-desc">Add, remove and deactivate trek staff members.</p>
          </div>
          <button class="add-btn" @click="goToAddStaff">+ Add Staff</button>
        </div>

        <div class="search-bar">
          <input v-model="staffSearch" placeholder="Search by name, email or ID" @input="loadStaff" />
        </div>

        <section class="panel">
          <table class="data-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Phone</th>
                <th>Role</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="staffList.length === 0">
                <td colspan="7" class="empty-row">No staff found. Add trek staff to manage treks.</td>
              </tr>
              <tr v-for="s in staffList" :key="s.id">
                <td>#{{ s.id }}</td>
                <td>{{ s.name }}</td>
                <td>{{ s.email }}</td>
                <td>{{ s.phone }}</td>
                <td>{{ s.role }}</td>
                <td>
                  <span
                    :class="s.active ? 'active-tag' : 'inactive-tag'"
                  >{{ s.active ? 'Active' : 'Deactivated' }}</span>
                </td>
                <td class="actions-cell">
                  <button class="sm-btn" @click="startEditStaff(s)">Edit</button>

                  <button
                    v-if="s.active"
                    class="sm-btn warn"
                    @click="deactivateStaff(s.id)"
                  >Deactivate</button>

                  <button class="sm-btn danger" @click="removeStaff(s.id)">Remove</button>
                </td>
              </tr>
            </tbody>
          </table>
        </section>
        <section class="panel" v-if="editingStaff">
          <h3>Edit Staff</h3>

          <div class="edit-form">
            <input v-model="editingStaff.name" placeholder="Name" />

            <input v-model="editingStaff.phone" placeholder="Phone" />

            <select v-model="editingStaff.gender" placeholder = "Select Gender">
              <option>Male</option>
              <option>Female</option>
              <option>Other</option>
            </select>

            <input type="number" v-model="editingStaff.experience" placeholder="Experience" />

            <input v-model="editingStaff.qualification" placeholder="Qualification" />

            <input type="number" v-model="editingStaff.salary" placeholder="Salary" />

            <input v-model="editingStaff.address" placeholder="Address" />

            <div class="edit-btns">
              <button class="save-btn" @click="saveStaff">Save</button>

              <button class="cancel-btn" @click="editingStaff=null">Cancel</button>
            </div>
          </div>
        </section>
      </div>

      <!-- USER MANAGE -->
      <div v-if="activeTab === 'users'">
        <div class="tab-header">
          <div>
            <p class="tab-desc">View all trekkers and blacklist or deactivate users.</p>
          </div>
        </div>

        <div class="search-bar">
          <input v-model="userSearch" placeholder="Search by name, email or ID" @input="loadUsers" />
        </div>

        <section class="panel">
          <table class="data-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Username</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="userList.length === 0">
                <td colspan="6" class="empty-row">No users registered yet.</td>
              </tr>
              <tr v-for="u in userList" :key="u.id">
                <td>#{{ u.id }}</td>
                <td>{{ u.name }}</td>
                <td>{{ u.email }}</td>
                <td>{{ u.username }}</td>
                <td>
                  <span
                    :class="u.active ? 'active-tag' : 'inactive-tag'"
                  >{{ u.active ? 'Active' : 'Blacklisted' }}</span>
                </td>

                <td class="actions-cell">
                  <button
                    class="sm-btn warn"
                    @click="toggleUserStatus(u)"
                  >{{ u.active ? "Blacklist" : "Unblacklist" }}</button>

                  <button class="sm-btn danger" @click="deleteUser(u.id)">Delete</button>
                </td>
              </tr>
            </tbody>
          </table>
        </section>
      </div>

      <!-- BOOKING HISTORY -->
      <div v-if="activeTab === 'bookings'">
        <div class="tab-header">
          <div>
            <p class="tab-desc">View all booking records and trekking history across the system.</p>
          </div>
        </div>

        <div class="search-bar">
          <input
            v-model="bookingSearch"
            placeholder="Search by user name, trek name or booking ID"
            @input="filterBookings"
          />
        </div>

        <section class="panel">
          <table class="data-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>User</th>
                <th>Trek</th>
                <th>Date</th>
                <th>Status</th>
                <th>Payment</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="filteredBookings.length === 0">
                <td colspan="7" class="empty-row">No booking records found.</td>
              </tr>
              <tr v-for="b in filteredBookings" :key="b.id">
                <td>#{{ b.id }}</td>
                <td>{{ b.user }}</td>
                <td>{{ b.trek }}</td>
                <td>{{ b.booking_date }}</td>
                <td>
                  <select v-model="b.status" @change="updateBookingStatus(b)">
                    <option>Booked</option>
                    <option>Cancelled</option>
                    <option>Completed</option>
                  </select>
                </td>
                <td>{{ b.payment_status }}</td>
                <td class="actions-cell">
                  <button class="sm-btn danger" @click="deleteBooking(b.id)">Delete</button>
                </td>
              </tr>
            </tbody>
          </table>
        </section>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import { useRouter } from "vue-router";
import api, { logout as clearAuth } from "../api";

const router = useRouter();

const activeTab = ref("dashboard");

const stats = ref({
  totalTreks: 0,
  totalStaff: 0,
  totalUsers: 0,
  totalBookings: 0
});

const recentBookings = ref([]);
const popularTreks = ref([]);

const trekList = ref([]);
const staffList = ref([]);
const userList = ref([]);
const allBookings = ref([]);

const trekSearch = ref("");
const staffSearch = ref("");
const userSearch = ref("");
const bookingSearch = ref("");

const editingTrek = ref(null);
const editingStaff = ref(null);

const pageTitle = computed(() => {
  if (activeTab.value === "treks") return "Trek Manage";
  if (activeTab.value === "staff") return "Staff Manage";
  if (activeTab.value === "users") return "User Manage";
  if (activeTab.value === "bookings") return "Booking History";

  return "Admin Dashboard";
});

const filteredBookings = computed(() => {
  if (!bookingSearch.value) {
    return allBookings.value;
  }

  const q = bookingSearch.value.toLowerCase();

  return allBookings.value.filter(b => {
    return (
      String(b.id).includes(q) ||
      (b.user && b.user.toLowerCase().includes(q)) ||
      (b.trek && b.trek.toLowerCase().includes(q))
    );
  });
});

const filterBookings = () => {};

const goToAddTrek = () => {
  router.push("/add_trek");
};

const goToAddStaff = () => {
  router.push("/add_staff");
};

const logout = () => {
  clearAuth();
  router.push("/login");
};

// CSV EXPORTS
const downloadCSV = async (url, filename) => {
  try {
    const response = await api.get(url, {
      responseType: "blob"
    });

    const blob = new Blob([response.data], {
      type: "text/csv"
    });

    const link = document.createElement("a");

    link.href = window.URL.createObjectURL(blob);

    link.download = filename;

    document.body.appendChild(link);

    link.click();

    document.body.removeChild(link);

    window.URL.revokeObjectURL(link.href);
  } catch (error) {
    console.log(error);

    alert("Unable to download CSV.");
  }
};

const exportTreks = () => {
  downloadCSV("/export/treks", "treks.csv");
};

const exportStaff = () => {
  downloadCSV("/export/staff", "staff.csv");
};

const exportUsers = () => {
  downloadCSV("/export/users", "users.csv");
};

const exportBookings = () => {
  downloadCSV("/export/bookings", "bookings.csv");
};

const switchTab = tab => {
  activeTab.value = tab;

  if (tab === "treks") {
    loadTreks();
    loadStaff();
  }

  if (tab === "staff") {
    loadStaff();
  }

  if (tab === "users") {
    loadUsers();
  }

  if (tab === "bookings") {
    loadAllBookings();
  }
};

const loadDashboard = async () => {
  try {
    const response = await api.get("/dashboard");

    stats.value = response.data.stats;

    recentBookings.value = response.data.bookings;

    popularTreks.value = response.data.popularTreks || [];
  } catch (error) {
    console.log(error);
  }
};

const loadTreks = async () => {
  try {
    const params = {};

    if (trekSearch.value) {
      params.search = trekSearch.value;
    }

    const response = await api.get("/treks", { params });

    trekList.value = response.data;
  } catch (error) {
    console.log(error);
  }
};

const loadStaff = async () => {
  try {
    const params = {};

    if (staffSearch.value) {
      params.search = staffSearch.value;
    }

    const response = await api.get("/staff", { params });

    staffList.value = response.data;
  } catch (error) {
    console.log(error);
  }
};

const loadUsers = async () => {
  try {
    const params = {};

    if (userSearch.value) {
      params.search = userSearch.value;
    }

    const response = await api.get("/users", { params });

    userList.value = response.data;
  } catch (error) {
    console.log(error);
  }
};

const loadAllBookings = async () => {
  try {
    const response = await api.get("/bookings");

    allBookings.value = response.data;
  } catch (error) {
    console.log(error);
  }
};

const startEditTrek = trek => {
  editingTrek.value = {
    id: trek.id,
    name: trek.name,
    location: trek.location,
    start_date: trek.start_date || "",
    end_date: trek.end_date || "",
    duration: trek.duration,
    slots: trek.slots,
    difficulty: trek.difficulty || "",
    status: trek.status,
    coordinator_id: trek.coordinator_id || ""
  };
};

const startEditStaff = (staff) => {

    editingStaff.value = {

        id: staff.id,

        name: staff.name,

        phone: staff.phone,

        gender: staff.gender,

        qualification: staff.qualification,

        experience: staff.experience,

        salary: staff.salary,

        address: staff.address

    };

};

const saveTrek = async () => {
  try {
    await api.put(`/treks/${editingTrek.value.id}`, {
      name: editingTrek.value.name,

      location: editingTrek.value.location,

      start_date: editingTrek.value.start_date,

      end_date: editingTrek.value.end_date,

      duration: editingTrek.value.duration,

      slots: editingTrek.value.slots,

      difficulty: editingTrek.value.difficulty,

      status: editingTrek.value.status,

      coordinator_id: editingTrek.value.coordinator_id || null
    });

    alert("Trek updated");

    editingTrek.value = null;

    loadTreks();

    loadDashboard();
  } catch (error) {
    alert(error.response?.data?.message || "Update failed");
  }
};

const saveStaff = async () => {

    try {

        await api.put(`/staff/${editingStaff.value.id}`, editingStaff.value);

        alert("Staff updated successfully");

        editingStaff.value = null;

        loadStaff();

    } catch (error) {

        alert(error.response?.data?.message || "Update failed");

    }

};

const deleteTrek = async id => {
  if (!confirm("Delete this trek?")) {
    return;
  }

  try {
    await api.delete(`/treks/${id}`);

    alert("Trek deleted");

    loadTreks();

    loadDashboard();
  } catch (error) {
    alert("Delete failed");
  }
};

const removeStaff = async id => {
  if (!confirm("Remove this staff member?")) {
    return;
  }

  try {
    await api.delete(`/staff/${id}`);

    alert("Staff removed");

    loadStaff();

    loadDashboard();
  } catch (error) {
    alert("Remove failed");
  }
};

const deactivateStaff = async id => {
  if (!confirm("Deactivate this staff?")) {
    return;
  }

  try {
    await api.put(`/staff/${id}/deactivate`);

    alert("Staff deactivated");

    loadStaff();
  } catch (error) {
    alert("Failed");
  }
};

const deactivateUser = async id => {
  if (!confirm("Blacklist this user?")) {
    return;
  }

  try {
    await api.put(`/users/${id}/deactivate`);

    alert("User blacklisted");

    loadUsers();

    loadDashboard();
  } catch (error) {
    alert("Failed");
  }
};

const updateBookingStatus = async b => {
  try {
    await api.put(`/bookings/${b.id}`, {
      status: b.status
    });

    alert("Booking updated");
  } catch (error) {
    alert("Update failed");
  }
};

const deleteBooking = async id => {
  if (!confirm("Delete this booking record?")) {
    return;
  }

  try {
    await api.delete(`/bookings/${id}`);

    alert("Booking deleted");

    loadAllBookings();

    loadDashboard();
  } catch (error) {
    alert("Delete failed");
  }
};

const approveStatus = async id => {
  try {
    await api.put(`/treks/${id}/approve-status`);

    alert("Status change approved");

    loadTreks();
  } catch (error) {
    alert(error.response?.data?.message || "Approve failed");
  }
};

const rejectStatus = async id => {
  try {
    await api.put(`/treks/${id}/reject-status`);

    alert("Status change rejected");

    loadTreks();
  } catch (error) {
    alert(error.response?.data?.message || "Reject failed");
  }
};

const deleteUser = async id => {
  if (!confirm("Delete this user permanently?")) return;

  try {
    await api.delete(`/users/${id}`);

    alert("User deleted successfully");

    loadUsers();
    loadDashboard();
  } catch (error) {
    alert("Delete failed");
    console.error(error);
  }
};

const toggleUserStatus = async u => {
  try {
    if (u.active) {
      await api.put(`/users/${u.id}/deactivate`);
    } else {
      await api.put(`/users/${u.id}/activate`);
    }

    await loadUsers();
    await loadDashboard();

    alert("User status updated");
  } catch (error) {
    alert("Operation failed");
    console.error(error);
  }
};

onMounted(() => {
  loadDashboard();
});
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.admin-page {
  display: flex;
  min-height: 100vh;
  font-family: "Poppins", sans-serif;
  background: #f5f7f4;
}

.sidebar {
  width: 260px;
  background: #264d36;
  color: white;
  padding: 25px;
}

.logo {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 40px;
}

.logo i {
  color: #d6b25e;
  margin-right: 8px;
}

.sidebar-menu {
  list-style: none;
}

.sidebar-menu li {
  padding: 14px 16px;
  margin-bottom: 8px;
  border-radius: 10px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 12px;
}

.sidebar-menu li.active,
.sidebar-menu li:hover {
  background: rgba(255, 255, 255, 0.12);
}

.sidebar-menu .logout {
  margin-top: 30px;
  color: #ffb4b4;
}

.main-content {
  flex: 1;
  padding: 25px 35px;
}

.top-navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.top-navbar h2 {
  color: #264d36;
}

.admin-profile {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #555;
}

.welcome-banner {
  background: linear-gradient(135deg, #264d36, #3d7a52);
  color: white;
  padding: 30px;
  border-radius: 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.tab-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.tab-header h3 {
  color: #264d36;
}

.add-btn {
  background: #d6b25e;
  border: none;
  color: #264d36;
  padding: 10px 20px;
  border-radius: 10px;
  font-weight: 600;
  cursor: pointer;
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

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 25px;
}

.stat-card {
  background: white;
  padding: 25px;
  border-radius: 16px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.06);
}

.stat-card i {
  font-size: 28px;
  color: #264d36;
}

.stat-card h2 {
  font-size: 32px;
  margin: 10px 0 5px;
  color: #264d36;
}

.stat-card span {
  color: #777;
}

.stat-card.clickable {
  cursor: pointer;
  transition: 0.2s;
}

.stat-card.clickable:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
}

.tab-desc {
  color: #777;
  font-size: 14px;
  margin-top: 5px;
}

.empty-row {
  text-align: center;
  color: #999;
  padding: 30px !important;
}

.panel {
  background: white;
  padding: 25px;
  border-radius: 16px;
  margin-bottom: 25px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.06);
}

.panel h3 {
  color: #264d36;
  margin-bottom: 15px;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th,
.data-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #eee;
  font-size: 14px;
}

.status {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 13px;
}

.status.booked {
  background: #e3f2fd;
  color: #1565c0;
}
.status.completed {
  background: #e8f5e9;
  color: #2e7d32;
}
.status.cancelled {
  background: #ffebee;
  color: #c62828;
}

.bottom-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.trek-card {
  padding: 15px;
  border: 1px solid #eee;
  border-radius: 10px;
  margin-top: 12px;
}

.action-btn {
  width: 100%;
  padding: 14px;
  margin-top: 12px;
  border: none;
  border-radius: 10px;
  background: #f0f4f1;
  color: #264d36;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 10px;
}

.action-btn:hover {
  background: #264d36;
  color: white;
}

.actions-cell {
  white-space: nowrap;
}

.sm-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 6px;
  background: #264d36;
  color: white;
  cursor: pointer;
  font-size: 12px;
  margin-right: 5px;
}

.sm-btn.danger {
  background: #c62828;
}

.sm-btn.warn {
  background: #ef6c00;
}

.active-tag {
  color: #2e7d32;
  font-weight: 600;
}

.inactive-tag {
  color: #c62828;
  font-weight: 600;
}

.pending-tag {
  color: #ef6c00;
  font-weight: 600;
}

.edit-form {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 15px;
  margin-top: 15px;
}

.edit-form input,
.edit-form select {
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

.edit-btns {
  grid-column: 1 / -1;
  display: flex;
  gap: 10px;
}

.save-btn {
  padding: 10px 20px;
  background: #264d36;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.cancel-btn {
  padding: 10px 20px;
  background: #eee;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

@media (max-width: 992px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .bottom-grid {
    grid-template-columns: 1fr;
  }
  .edit-form {
    grid-template-columns: 1fr;
  }
}

/* ===========================
   Reports
=========================== */

.reports-panel {
  margin-top: 30px;
}

.report-header {
  display: flex;

  justify-content: space-between;

  align-items: center;

  margin-bottom: 25px;
}

.report-header h3 {
  margin: 0;

  font-size: 24px;
}

.report-header p {
  color: #777;

  margin-top: 6px;
}

.report-header i {
  font-size: 40px;

  color: #1f5132;
}

.report-grid {
  display: grid;

  grid-template-columns: repeat(4, 1fr);

  gap: 20px;
}

.report-btn {
  background: white;

  border: 2px solid #e6e6e6;

  border-radius: 14px;

  padding: 28px;

  cursor: pointer;

  transition: 0.3s;

  display: flex;

  flex-direction: column;

  align-items: center;

  gap: 12px;

  font-weight: 600;

  font-size: 18px;
}

.report-btn i {
  font-size: 34px;

  color: #1f5132;
}

.report-btn:hover {
  background: #1f5132;

  color: white;

  transform: translateY(-4px);
}

.report-btn:hover i {
  color: white;
}

@media (max-width: 900px) {
  .report-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 600px) {
  .report-grid {
    grid-template-columns: 1fr;
  }
}
</style>

