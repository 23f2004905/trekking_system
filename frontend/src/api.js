import axios from "axios";

const api = axios.create({
    baseURL: "http://127.0.0.1:5000"
});

api.interceptors.request.use((config) => {

    const token = localStorage.getItem("token");

    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }

    return config;

});

export default api;

export function saveLogin(data) {

    localStorage.setItem("token", data.token);
    localStorage.setItem("role", data.user.role);
    localStorage.setItem("user", JSON.stringify(data.user));

}

export function logout() {

    localStorage.removeItem("token");
    localStorage.removeItem("role");
    localStorage.removeItem("user");

}

export function getRole() {

    return localStorage.getItem("role");

}

export function getUser() {

    return JSON.parse(localStorage.getItem("user"));

}

export function getStaffProfile() {

    return api.get("/staff/profile");

}

/* ===========================
        TREKS
=========================== */

export function getTreks(params = {}) {

    return api.get("/treks", {
        params
    });

}

export function getTrek(id) {

    return api.get(`/trek/${id}`);

}

export function bookTrek(id) {

    return api.post(`/book/${id}`);

}

/* ===========================
        BOOKINGS
=========================== */

export function getMyBookings() {

    return api.get("/my_bookings");

}