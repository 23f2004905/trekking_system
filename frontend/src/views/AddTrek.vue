<template>
    <div class="trek-page">
        <div class="page-header">
            <button class="back-btn" @click="goBack">
                <i class="bi bi-arrow-left"></i> Dashboard
            </button>
            <h2>Add New Trek</h2>
        </div>

        <div class="trek-card">
            <h3><i class="bi bi-tree-fill"></i> Trek Details</h3>

            <form @submit.prevent="addTrek">
                <div class="row">
                    <div class="input-group">
                        <label>Trek Name</label>
                        <input v-model="trekName" type="text" placeholder="Enter trek name">
                    </div>
                    <div class="input-group">
                        <label>Location</label>
                        <input v-model="trekLocation" type="text" placeholder="Enter location">
                    </div>
                </div>

                <div class="row">
                    <div class="input-group">
                        <label>Duration</label>
                        <input v-model="duration" type="text" placeholder="e.g. 5 days">
                    </div>
                    <div class="input-group">
                        <label>Available Slots</label>
                        <input v-model="slots" type="number" placeholder="Number of slots">
                    </div>
                </div>

                <div class="row">
                    <div class="input-group">
                        <label>Start Date</label>
                        <input v-model="startDate" type="date">
                    </div>
                    <div class="input-group">
                        <label>End Date</label>
                        <input v-model="endDate" type="date">
                    </div>
                </div>

                <div class="row">
                    <div class="input-group">
                        <label>Difficulty</label>
                        <select v-model="difficulty">
                            <option value="">Select</option>
                            <option>Easy</option>
                            <option>Moderate</option>
                            <option>Hard</option>
                        </select>
                    </div>
                    <div class="input-group">
                        <label>Assign Staff</label>
                        <select v-model="coordinatorId">
                            <option value="">Select staff</option>
                            <option v-for="s in staffList" :key="s.user_id" :value="s.user_id">
                                {{ s.name }}
                            </option>
                        </select>
                    </div>
                </div>

                <div class="buttons">
                    <button type="button" class="cancel-btn" @click="goBack">Cancel</button>
                    <button type="submit" class="save-btn">Add Trek</button>
                </div>
            </form>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api from "../api";

const router = useRouter();

const trekName = ref("");
const trekLocation = ref("");
const duration = ref("");
const slots = ref("");
const difficulty = ref("");
const startDate = ref("");
const endDate = ref("");
const coordinatorId = ref("");
const staffList = ref([]);

const goBack = () => {
    router.push("/admin");
};

const loadStaff = async () => {

    try {

        const response = await api.get("/staff");

        staffList.value = response.data;

    }

    catch (error) {

        console.log(error);

    }

};

const addTrek = async () => {

    if (!trekName.value || !trekLocation.value || !difficulty.value) {

        alert("Please fill trek name, location and difficulty");

        return;

    }

    if (!startDate.value || !endDate.value) {

        alert("Please select start and end dates");

        return;

    }

    if (!slots.value || Number(slots.value) <= 0) {

        alert("Slots must be at least 1");

        return;

    }

    try {

        await api.post("/add_trek", {
            name: trekName.value,
            location: trekLocation.value,
            duration: duration.value,
            slots: slots.value,
            difficulty: difficulty.value,
            start_date: startDate.value,
            end_date: endDate.value,
            coordinator_id: coordinatorId.value || null,
            status: "Upcoming"
        });

        alert("Trek added successfully");

        router.push("/admin");

    }

    catch (error) {

        if (error.response) {
            alert(error.response.data.message);
        } else {
            alert("Failed to add trek");
        }

    }

};

onMounted(() => {
    loadStaff();
});

</script>

<style scoped>
.trek-page {
    padding: 30px;
    font-family: 'Poppins', sans-serif;
    background: #f5f7f4;
    min-height: 100vh;
}

.page-header { margin-bottom: 25px; }

.back-btn {
    border: none;
    background: none;
    color: #264D36;
    cursor: pointer;
    font-weight: 600;
    margin-bottom: 10px;
}

.trek-card {
    background: white;
    padding: 30px;
    border-radius: 16px;
    max-width: 800px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.06);
}

.row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
    margin-bottom: 18px;
}

.input-group label {
    display: block;
    margin-bottom: 8px;
    font-weight: 600;
    color: #35523F;
}

.input-group input,
.input-group select {
    width: 100%;
    padding: 12px;
    border: 1px solid #ddd;
    border-radius: 10px;
}

.buttons {
    display: flex;
    gap: 15px;
    margin-top: 25px;
}

.cancel-btn {
    padding: 12px 25px;
    border: 1px solid #ccc;
    background: white;
    border-radius: 10px;
    cursor: pointer;
}

.save-btn {
    padding: 12px 25px;
    border: none;
    background: #264D36;
    color: white;
    border-radius: 10px;
    cursor: pointer;
}
</style>
