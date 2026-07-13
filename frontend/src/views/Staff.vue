<template>
<div class="staff-page">
    <aside class="sidebar">
        <div class="logo">
            <i class="bi bi-signpost-2-fill"></i>
            <span>TrailScape Staff</span>
        </div>
        <ul class="menu">
            <li class="active">My Treks</li>
            <li @click="logout">Logout</li>
        </ul>
    </aside>

    <main class="main">
        <h2>Staff Dashboard</h2>
        <p class="sub">Manage your assigned treks and participants</p>

        <div class="stats">
            <div class="stat-box">
                <h3>{{ assignedTreks.length }}</h3>
                <span>Assigned Treks</span>
            </div>
        </div>

        <div class="search-bar">
            <input
                v-model="trekSearch"
                placeholder="Search by name, location or ID"
                @input="loadDashboard"
            >
        </div>

        <div v-if="assignedTreks.length === 0" class="empty">
            No treks assigned yet.
        </div>

        <div class="trek-grid">
            <div class="trek-item" v-for="trek in assignedTreks" :key="trek.id">
                <h4>{{ trek.name }}</h4>
                <p>{{ trek.location }} · {{ trek.duration }}</p>
                <p>Status: <strong>{{ trek.status }}</strong></p>
                <p v-if="trek.pending_status" class="pending">
                    Pending approval: {{ trek.pending_status }}
                </p>
                <p>Participants: {{ trek.participants }} / {{ trek.slots }}</p>
                <p>Available: {{ trek.available_slots }}</p>

                <div class="actions">
                    <select v-model="trek.newStatus" @change="updateStatus(trek)">
                        <option disabled value="">Request status change</option>
                        <option value="Ongoing">Ongoing</option>
                        <option value="Completed">Completed</option>
                    </select>

                    <input
                        type="number"
                        v-model="trek.newSlots"
                        placeholder="Update slots"
                        @blur="updateSlots(trek)"
                    >

                    <button @click="viewParticipants(trek)">
                        View Participants
                    </button>
                </div>

                <div v-if="trek.showParticipants" class="participants">
                    <h5>Registered Trekkers</h5>
                    <ul>
                        <li v-for="p in trek.participantList" :key="p.id">
                            {{ p.user }} - {{ p.status }} ({{ p.date }})
                        </li>
                    </ul>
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
const assignedTreks = ref([]);
const trekSearch = ref("");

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

    }

    catch (error) {

        console.log(error);

        alert("Could not load staff dashboard");

    }

};

const updateStatus = async (trek) => {

    try {

        const response = await api.put(`/staff/treks/${trek.id}/status`, {
            status: trek.newStatus
        });

        alert(response.data.message || "Status update submitted for approval");

        loadDashboard();

    }

    catch (error) {

        alert(error.response?.data?.message || "Update failed");

    }

};

const updateSlots = async (trek) => {

    try {

        await api.put(`/staff/treks/${trek.id}/slots`, {
            slots: trek.newSlots
        });

        trek.slots = trek.newSlots;

        alert("Slots updated");

    }

    catch (error) {

        alert(error.response?.data?.message || "Update failed");

    }

};

const viewParticipants = async (trek) => {

    try {

        const response = await api.get(`/staff/treks/${trek.id}/participants`);

        trek.participantList = response.data;

        trek.showParticipants = !trek.showParticipants;

    }

    catch (error) {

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
    font-family: 'Poppins', sans-serif;
}

.sidebar {
    width: 240px;
    background: #264D36;
    color: white;
    padding: 25px;
}

.logo { font-size: 20px; font-weight: 700; margin-bottom: 30px; }

.menu { list-style: none; }

.menu li {
    padding: 12px;
    cursor: pointer;
    border-radius: 8px;
    margin-bottom: 8px;
}

.menu li.active,
.menu li:hover { background: rgba(255,255,255,0.15); }

.main { flex: 1; padding: 30px; background: #f5f7f4; }

.sub { color: #666; margin-bottom: 20px; }

.search-bar { margin-bottom: 20px; }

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

.stats { margin-bottom: 25px; }

.stat-box {
    background: white;
    padding: 20px;
    border-radius: 12px;
    display: inline-block;
    min-width: 150px;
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
    box-shadow: 0 3px 12px rgba(0,0,0,0.06);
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
    background: #264D36;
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

.participants ul { list-style: none; padding: 0; }

.participants li { padding: 6px 0; font-size: 14px; }

.empty { color: #888; padding: 40px; text-align: center; }
</style>
