<template>
<div class="dashboard-page">

    <!-- Sidebar -->

    <aside class="sidebar">

        <div class="logo">
            <i class="bi bi-signpost-2-fill"></i>
            <span>TrailScape</span>
        </div>

        <ul class="menu">

            <li class="active">
                <i class="bi bi-speedometer2"></i>
                Dashboard
            </li>

            <li @click="$router.push('/my_bookings')">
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

        <h2>Welcome Back 👋</h2>

        <p class="sub">
            Discover your next adventure with TrailScape.
        </p>

        <!-- Statistics -->

        <div class="stats">

            <div class="stat-box">
                <h3>{{ stats.available }}</h3>
                <span>Available Treks</span>
            </div>

            <div class="stat-box">
                <h3>{{ stats.bookings }}</h3>
                <span>My Bookings</span>
            </div>

            <div class="stat-box">
                <h3>{{ stats.upcoming }}</h3>
                <span>Upcoming</span>
            </div>

            <div class="stat-box">
                <h3>{{ stats.completed }}</h3>
                <span>Completed</span>
            </div>

        </div>

        <!-- Search -->

        <div class="search-row">

            <input
                v-model="search"
                @input="loadDashboard"
                placeholder="Search treks..."
            >

            <select
                v-model="locationFilter"
                @change="loadDashboard"
            >
                <option value="">All Locations</option>
                <option
                    v-for="loc in locations"
                    :key="loc"
                >
                    {{ loc }}
                </option>
            </select>

            <select
                v-model="difficultyFilter"
                @change="loadDashboard"
            >
                <option value="">Difficulty</option>
                <option>Easy</option>
                <option>Moderate</option>
                <option>Hard</option>
            </select>

            <select
                v-model="statusFilter"
                @change="loadDashboard"
            >
                <option value="">Status</option>
                <option>Upcoming</option>
                <option>Ongoing</option>
                <option>Completed</option>
            </select>

        </div>

        <!-- Trek Cards -->

        <div
            v-if="treks.length===0"
            class="empty"
        >
            No treks found.
        </div>

        <div class="trek-grid">

            <div
                class="trek-card"
                v-for="trek in treks"
                :key="trek.id"
            >

                <img
    :src="trek.image || defaultImage"
    alt="trek"
/>

                <div class="trek-body">

                    <h3>{{ trek.name }}</h3>

                    <p class="location">
                        📍 {{ trek.location }}
                    </p>

                    <div class="badge-row">

                        <span class="difficulty">
                            {{ trek.difficulty }}
                        </span>

                        <span class="status">
                            {{ trek.status }}
                        </span>

                    </div>

                    <p>
                        <strong>Duration:</strong>
                        {{ trek.duration }}
                    </p>

                    <p>
                        <strong>Start:</strong>
                        {{ trek.start_date }}
                    </p>

                    <p>
                        <strong>Slots:</strong>
                        {{ trek.available_slots }}
                    </p>

                    <div class="buttons">

                        <button
                            class="details-btn"
                            @click="viewDetails(trek.id)"
                        >
                            View Details
                        </button>

                        <button
                        v-if="!isBooked(trek.id)"
                        class="book-btn"
                        @click="bookTrek(trek.id)"
                    >
                        Book Now
                    </button>

                    <button
                        v-else-if="getBooking(trek.id).payment_status==='Pending'"
                        class="book-btn"
                        @click="payNow(getBooking(trek.id).id)"
                    >
                        Pay Now
                    </button>

                    <button
                        v-else-if="getBooking(trek.id).payment_status==='Paid'"
                        class="book-btn"
                        disabled
                    >
                        Paid ✓
                    </button>

                    <button
                        v-else-if="getBooking(trek.id).payment_status==='Refunded'"
                        class="book-btn"
                        disabled
                    >
                        Refunded
                    </button>
                                            

                    </div>

                </div>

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

const treks = ref([]);
const bookings = ref([]);
const locations = ref([]);

const search = ref("");
const locationFilter = ref("");
const difficultyFilter = ref("");
const statusFilter = ref("");

const defaultImage =
"https://images.unsplash.com/photo-1464822759023-fed622ff2c3?w=1200";

const stats = ref({
    available: 0,
    bookings: 0,
    upcoming: 0,
    completed: 0
});

const logout = () => {

    clearAuth();

    router.push("/login");

};

const loadDashboard = async () => {

    try {

        const params = {};

        if (search.value)
            params.search = search.value;

        if (locationFilter.value)
            params.location = locationFilter.value;

        if (difficultyFilter.value)
            params.difficulty = difficultyFilter.value;

        if (statusFilter.value)
            params.status = statusFilter.value;

        const response = await api.get("/treks", {
            params
        });

        treks.value = response.data;

        locations.value = [
            ...new Set(
                response.data.map(t => t.location)
            )
        ];

        stats.value.available =
            response.data.length;

        stats.value.upcoming =
            response.data.filter(
                t => t.status === "Upcoming"
            ).length;

        stats.value.completed =
            response.data.filter(
                t => t.status === "Completed"
            ).length;

        await loadBookingCount();
        await loadBookings();

    }

    catch (error) {

        console.log(error);

        alert("Unable to load treks.");

    }

};

const loadBookingCount = async () => {

    try {

        const response = await api.get("/my_bookings");

        stats.value.bookings =
            response.data.length;

    }

    catch (error) {

        console.log(error);

    }

};

const loadBookings = async () => {

    try {

        const res = await api.get("/my_bookings")

        bookings.value = res.data

    }

    catch(err){

        console.log(err)

    }

}

const getBooking = (trekId) => {

    return bookings.value.find(
        b => b.trek_id === trekId
    )

}

const isBooked = (trekId) => {

    return !!getBooking(trekId)

}

const viewDetails = (id) => {

    router.push(`/trek/${id}`);

};

const bookTrek = async (id) => {

    try {

        const res = await api.post(`/book/${id}`)

        alert(res.data.message)

        await loadDashboard()

    }

    catch(err){

        alert(
            err.response?.data?.message || "Booking failed"
        )

    }

}


const payNow = async (bookingId) => {

    try{

        const res = await api.put(
            `/booking/${bookingId}/pay`
        )

        alert(res.data.message)

        await loadDashboard()

    }

    catch(err){

        alert(
            err.response?.data?.message || "Payment failed"
        )

    }

}

onMounted(() => {

    loadDashboard();

});

</script>

<style scoped>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:'Poppins',sans-serif;
}

.dashboard-page{
    display:flex;
    min-height:100vh;
    background:#f5f7f4;
}

/* =========================
        SIDEBAR
========================= */

.sidebar{
    width:250px;
    background:#264D36;
    color:white;
    padding:30px 22px;
}

.logo{
    display:flex;
    align-items:center;
    gap:12px;
    font-size:24px;
    font-weight:700;
    margin-bottom:45px;
}

.logo i{
    font-size:28px;
    color:#F4D67A;
}

.menu{
    list-style:none;
}

.menu li{
    display:flex;
    align-items:center;
    gap:12px;
    padding:14px 16px;
    margin-bottom:10px;
    border-radius:12px;
    cursor:pointer;
    transition:.3s;
    font-weight:500;
}

.menu li:hover,
.menu li.active{
    background:rgba(255,255,255,.14);
}

.menu i{
    font-size:18px;
}

/* =========================
        MAIN
========================= */

.main{
    flex:1;
    padding:35px;
}

.main h2{
    font-size:34px;
    color:#264D36;
}

.sub{
    margin-top:8px;
    color:#666;
    margin-bottom:30px;
}

/* =========================
        STATS
========================= */

.stats{
    display:grid;
    grid-template-columns:repeat(4,1fr);
    gap:20px;
    margin-bottom:30px;
}

.stat-box{
    background:white;
    border-radius:16px;
    padding:25px;
    box-shadow:0 5px 18px rgba(0,0,0,.08);
}

.stat-box h3{
    color:#264D36;
    font-size:34px;
    margin-bottom:8px;
}

.stat-box span{
    color:#666;
    font-size:15px;
}

/* =========================
        SEARCH
========================= */

.search-row{
    display:grid;
    grid-template-columns:2fr 1fr 1fr 1fr;
    gap:15px;
    margin-bottom:30px;
}

.search-row input,
.search-row select{

    height:48px;

    border:1px solid #ddd;

    border-radius:10px;

    padding:0 15px;

    outline:none;

    background:white;

    font-size:15px;

}

.search-row input:focus,
.search-row select:focus{

    border-color:#264D36;

}

/* =========================
        TREKS
========================= */

.trek-grid{

    display:grid;

    grid-template-columns:
    repeat(auto-fill,minmax(320px,1fr));

    gap:25px;

}

.trek-card{

    background:white;

    border-radius:18px;

    overflow:hidden;

    box-shadow:0 6px 18px rgba(0,0,0,.08);

    transition:.3s;

}

.trek-card:hover{

    transform:translateY(-5px);

}

.trek-image{

    width:100%;

    height:220px;

    object-fit:cover;

}

.trek-body{

    padding:22px;

}

.trek-body h3{

    color:#264D36;

    margin-bottom:10px;

    font-size:24px;

}

.location{

    color:#777;

    margin-bottom:15px;

}

/* =========================
        BADGES
========================= */

.badge-row{

    display:flex;

    justify-content:space-between;

    margin-bottom:18px;

}

.difficulty{

    background:#E3F2FD;

    color:#1565C0;

    padding:6px 14px;

    border-radius:20px;

    font-size:13px;

    font-weight:600;

}

.status{

    background:#E8F5E9;

    color:#2E7D32;

    padding:6px 14px;

    border-radius:20px;

    font-size:13px;

    font-weight:600;

}

/* =========================
        DETAILS
========================= */

.trek-body p{

    margin-bottom:10px;

    color:#555;

    font-size:15px;

    line-height:1.5;

}

.trek-body strong{

    color:#264D36;

}

/* =========================
        BUTTONS
========================= */

.buttons{

    display:flex;

    gap:12px;

    margin-top:20px;

}

.details-btn{

    flex:1;

    height:46px;

    border:2px solid #264D36;

    background:white;

    color:#264D36;

    border-radius:10px;

    cursor:pointer;

    font-weight:600;

    transition:.3s;

}

.details-btn:hover{

    background:#264D36;

    color:white;

}

.book-btn{

    flex:1;

    height:46px;

    border:none;

    background:#264D36;

    color:white;

    border-radius:10px;

    cursor:pointer;

    font-weight:600;

    transition:.3s;

}

.book-btn:hover{

    background:#1B3525;

    transform:translateY(-2px);

}

/* =========================
        EMPTY
========================= */

.empty{

    text-align:center;

    padding:60px;

    color:#888;

    font-size:18px;

}

/* =========================
        RESPONSIVE
========================= */

@media(max-width:1200px){

    .stats{

        grid-template-columns:repeat(2,1fr);

    }

    .search-row{

        grid-template-columns:1fr 1fr;

    }

}

@media(max-width:900px){

    .dashboard-page{

        flex-direction:column;

    }

    .sidebar{

        width:100%;

    }

    .menu{

        display:flex;

        justify-content:space-around;

        flex-wrap:wrap;

    }

    .menu li{

        margin-bottom:8px;

    }

    .main{

        padding:20px;

    }

}

@media(max-width:768px){

    .stats{

        grid-template-columns:1fr;

    }

    .search-row{

        grid-template-columns:1fr;

    }

    .trek-grid{

        grid-template-columns:1fr;

    }

    .buttons{

        flex-direction:column;

    }

    .details-btn,
    .book-btn{

        width:100%;

    }

}

</style>