<template>
  <div class="booking-page">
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

        <li class="active">
          <i class="bi bi-journal-check"></i>
          My Bookings
        </li>

        <li @click="$router.push('/profile')">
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
      <h2>My Bookings</h2>

      <p class="sub">View and manage all your trek bookings.</p>

      <!-- Statistics -->

      <div class="stats">
        <div class="stat-box">
          <h3>{{ bookedCount }}</h3>
          <span>Booked</span>
        </div>

        <div class="stat-box">
          <h3>{{ completedCount }}</h3>
          <span>Completed</span>
        </div>

        <div class="stat-box">
          <h3>{{ cancelledCount }}</h3>
          <span>Cancelled</span>
        </div>
      </div>

      <!-- Search -->

      <div class="search-box">
        <input v-model="search" placeholder="Search by trek name..." @input="filterBookings" />
      </div>

      <!-- Empty -->

      <div v-if="filteredBookings.length===0" class="empty">No bookings found.</div>

      <!-- Cards -->

      <div class="booking-grid">
        <div class="booking-card" v-for="booking in filteredBookings" :key="booking.id">
          <div class="card-header">
            <h3>{{ booking.trek }}</h3>

            <span class="status" :class="booking.status.toLowerCase()">{{ booking.status }}</span>
          </div>

          <p>
            <strong>📍 Location:</strong>
            {{ booking.location }}
          </p>

          <p>
            <strong>📅 Booking Date:</strong>
            {{ booking.booking_date }}
          </p>

          <p>
            <strong>💳 Payment:</strong>
            {{ booking.payment_status }}
          </p>

          <div class="buttons">
            <button class="view-btn" @click="viewTrek(booking.trek_id)">View Trek</button>

            <button
              v-if="booking.status==='Booked'"
              class="cancel-btn"
              @click="cancelBooking(booking.id)"
            >Cancel Booking</button>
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

const bookings = ref([]);

const search = ref("");

/* ===========================
        LOGOUT
=========================== */

const logout = () => {
  clearAuth();

  router.push("/login");
};

/* ===========================
        LOAD BOOKINGS
=========================== */

const loadBookings = async () => {
  try {
    const response = await api.get("/my_bookings");

    bookings.value = response.data;
  } catch (error) {
    console.log(error);

    alert("Unable to load bookings.");
  }
};

/* ===========================
        SEARCH
=========================== */

const filteredBookings = computed(() => {
  if (!search.value) {
    return bookings.value;
  }

  return bookings.value.filter(booking =>
    booking.trek.toLowerCase().includes(search.value.toLowerCase())
  );
});

const filterBookings = () => {
  // Triggered automatically by computed property
};

/* ===========================
        STATISTICS
=========================== */

const bookedCount = computed(() => {
  return bookings.value.filter(booking => booking.status === "Booked").length;
});

const completedCount = computed(() => {
  return bookings.value.filter(booking => booking.status === "Completed")
    .length;
});

const cancelledCount = computed(() => {
  return bookings.value.filter(booking => booking.status === "Cancelled")
    .length;
});

/* ===========================
        VIEW TREK
=========================== */

const viewTrek = trekId => {
  router.push(`/trek/${trekId}`);
};

/* ===========================
        CANCEL BOOKING
=========================== */

const cancelBooking = async bookingId => {
  const confirmCancel = confirm("Do you want to cancel this booking?");

  if (!confirmCancel) {
    return;
  }

  try {
    const response = await api.put(`/booking/${bookingId}/cancel`);

    alert(response.data.message);

    loadBookings();
  } catch (error) {
    alert(error.response?.data?.message || "Unable to cancel booking.");
  }
};

/* ===========================
        ON LOAD
=========================== */

onMounted(() => {
  loadBookings();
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

.booking-page {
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
        STATS
=========================== */

.stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 30px;
}

.stat-box {
  background: white;
  border-radius: 16px;
  padding: 25px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);
}

.stat-box h3 {
  font-size: 34px;
  color: #264d36;
  margin-bottom: 8px;
}

.stat-box span {
  color: #666;
}

/* ===========================
        SEARCH
=========================== */

.search-box {
  margin-bottom: 30px;
}

.search-box input {
  width: 100%;
  max-width: 420px;

  height: 48px;

  border: 1px solid #ddd;

  border-radius: 10px;

  padding: 0 16px;

  outline: none;

  background: white;

  font-size: 15px;
}

.search-box input:focus {
  border-color: #264d36;

  box-shadow: 0 0 0 3px rgba(38, 77, 54, 0.1);
}

/* ===========================
        CARDS
=========================== */

.booking-grid {
  display: grid;

  grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));

  gap: 22px;
}

.booking-card {
  background: white;

  border-radius: 18px;

  padding: 22px;

  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);

  transition: 0.3s;
}

.booking-card:hover {
  transform: translateY(-5px);
}

.card-header {
  display: flex;

  justify-content: space-between;

  align-items: center;

  margin-bottom: 18px;
}

.card-header h3 {
  color: #264d36;

  font-size: 24px;
}
/* ===========================
        STATUS BADGES
=========================== */

.status {
  padding: 7px 14px;

  border-radius: 20px;

  font-size: 13px;

  font-weight: 600;

  color: white;
}

.status.booked {
  background: #2e7d32;
}

.status.completed {
  background: #1565c0;
}

.status.cancelled {
  background: #c62828;
}

/* ===========================
        CARD CONTENT
=========================== */

.booking-card p {
  margin-bottom: 12px;

  color: #555;

  line-height: 1.6;

  font-size: 15px;
}

.booking-card strong {
  color: #264d36;
}

/* ===========================
        BUTTONS
=========================== */

.buttons {
  display: flex;

  gap: 12px;

  margin-top: 20px;
}

.view-btn {
  flex: 1;

  height: 46px;

  border: 2px solid #264d36;

  background: white;

  color: #264d36;

  border-radius: 10px;

  cursor: pointer;

  font-weight: 600;

  transition: 0.3s;
}

.view-btn:hover {
  background: #264d36;

  color: white;
}

.cancel-btn {
  flex: 1;

  height: 46px;

  border: none;

  background: #c62828;

  color: white;

  border-radius: 10px;

  cursor: pointer;

  font-weight: 600;

  transition: 0.3s;
}

.cancel-btn:hover {
  background: #b71c1c;

  transform: translateY(-2px);
}

/* ===========================
        EMPTY STATE
=========================== */

.empty {
  background: white;

  padding: 60px;

  border-radius: 18px;

  text-align: center;

  color: #777;

  font-size: 18px;

  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);
}

/* ===========================
        RESPONSIVE
=========================== */

@media (max-width: 1200px) {
  .stats {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 900px) {
  .booking-page {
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
  .stats {
    grid-template-columns: 1fr;
  }

  .booking-grid {
    grid-template-columns: 1fr;
  }

  .buttons {
    flex-direction: column;
  }

  .view-btn,
  .cancel-btn {
    width: 100%;
  }

  .search-box input {
    max-width: 100%;
  }
}
</style>