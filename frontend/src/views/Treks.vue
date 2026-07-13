<template>
<div class="treks-page">
    <header class="header">
        <RouterLink to="/" class="logo">
            <i class="bi bi-signpost-2-fill"></i> TrailScape
        </RouterLink>
        <div class="nav-links">
            <RouterLink to="/home">Home</RouterLink>
            <RouterLink to="/dashboard" v-if="isLoggedIn">My Dashboard</RouterLink>
            <RouterLink to="/login" v-if="!isLoggedIn">Login</RouterLink>
        </div>
    </header>

    <section class="hero">
        <h1>Explore Treks</h1>
        <p>Find your next adventure</p>
    </section>

    <section class="filters">
        <input v-model="search" placeholder="Search by name or location" @input="loadTreks">
        <select v-model="difficulty" @change="loadTreks">
            <option value="">All Difficulty</option>
            <option>Easy</option>
            <option>Moderate</option>
            <option>Hard</option>
        </select>
        <input v-model="location" placeholder="Location" @input="loadTreks">
        <input v-model="duration" placeholder="Duration" @input="loadTreks">
    </section>

    <section class="trek-list">
        <div v-if="treks.length === 0" class="empty">
            No treks found.
        </div>

        <div class="trek-card" v-for="trek in treks" :key="trek.id">
            <h3>{{ trek.name }}</h3>
            <p class="loc"><i class="bi bi-geo-alt"></i> {{ trek.location }}</p>
            <p>Duration: {{ trek.duration || 'N/A' }}</p>
            <p>Difficulty: {{ trek.difficulty || 'N/A' }}</p>
            <p>Start: {{ trek.start_date || 'N/A' }}</p>
            <p>Available Slots: {{ trek.available_slots }} / {{ trek.slots }}</p>
            <span class="badge" :class="trek.status.toLowerCase()">{{ trek.status }}</span>

            <button
                v-if="isLoggedIn && canBook(trek)"
                @click="bookTrek(trek)"
                class="book-btn"
            >
                Book Now
            </button>

            <span
                v-else-if="isLoggedIn && trek.already_booked"
                class="booked-tag"
            >
                Booked
            </span>

            <span
                v-else-if="isLoggedIn && trek.available_slots <= 0 && isBookable(trek)"
                class="full-tag"
            >
                Full
            </span>

            <RouterLink v-else-if="!isLoggedIn" to="/login" class="book-btn">
                Login to Book
            </RouterLink>
        </div>
    </section>
</div>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import { RouterLink } from "vue-router";
import api from "../api";

const treks = ref([]);
const search = ref("");
const difficulty = ref("");
const location = ref("");
const duration = ref("");

const isLoggedIn = computed(() => {
    return !!localStorage.getItem("token");
});

const isBookable = (trek) => {
    return ["Upcoming", "Open"].includes(trek.status);
};

const canBook = (trek) => {
    return isBookable(trek) && trek.available_slots > 0 && !trek.already_booked;
};

const loadTreks = async () => {

    try {

        const params = {};

        if (search.value) params.search = search.value;
        if (difficulty.value) params.difficulty = difficulty.value;
        if (location.value) params.location = location.value;
        if (duration.value) params.duration = duration.value;

        params.bookable_only = true;

        const response = await api.get("/treks", { params });

        treks.value = response.data;

    }

    catch (error) {

        console.log(error);

    }

};

const bookTrek = async (trek) => {

    try {

        await api.post("/bookings", {
            trek_id: trek.id
        });

        alert("Trek booked successfully!");

        loadTreks();

    }

    catch (error) {

        if (error.response) {
            alert(error.response.data.message);
        } else {
            alert("Booking failed");
        }

    }

};

onMounted(() => {
    loadTreks();
});

</script>

<style scoped>
.treks-page {
    min-height: 100vh;
    font-family: 'Poppins', sans-serif;
    background: #f8f8f4;
}

.header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 40px;
    background: white;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}

.logo {
    font-size: 22px;
    font-weight: 700;
    color: #264D36;
    text-decoration: none;
}

.nav-links a {
    margin-left: 20px;
    color: #264D36;
    text-decoration: none;
    font-weight: 500;
}

.hero {
    text-align: center;
    padding: 50px 20px 30px;
}

.hero h1 { color: #264D36; font-size: 36px; }

.filters {
    display: flex;
    gap: 15px;
    padding: 0 40px 30px;
    flex-wrap: wrap;
}

.filters input,
.filters select {
    padding: 12px 16px;
    border: 1px solid #ddd;
    border-radius: 10px;
    min-width: 180px;
}

.trek-list {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 25px;
    padding: 0 40px 60px;
}

.trek-card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.06);
}

.trek-card h3 { color: #264D36; margin-bottom: 10px; }

.loc { color: #666; margin-bottom: 8px; }

.badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    margin-top: 10px;
}

.badge.open { background: #e8f5e9; color: #2e7d32; }
.badge.upcoming { background: #fff3e0; color: #ef6c00; }
.badge.closed { background: #ffebee; color: #c62828; }

.booked-tag,
.full-tag {
    display: block;
    width: 100%;
    margin-top: 15px;
    padding: 12px;
    border-radius: 10px;
    text-align: center;
    font-weight: 600;
}

.booked-tag {
    background: #e3f2fd;
    color: #1565c0;
}

.full-tag {
    background: #fce4ec;
    color: #c62828;
}

.book-btn {
    display: block;
    width: 100%;
    margin-top: 15px;
    padding: 12px;
    background: #264D36;
    color: white;
    border: none;
    border-radius: 10px;
    text-align: center;
    text-decoration: none;
    cursor: pointer;
    font-weight: 600;
}

.empty { grid-column: 1 / -1; text-align: center; color: #888; padding: 40px; }
</style>
