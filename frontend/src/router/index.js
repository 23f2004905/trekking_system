import { createRouter, createWebHistory } from "vue-router";
import { getRole } from "../api";

const routes = [

    {
        path: "/",
        component: () => import("../views/Home.vue")
    },
    {
        path: "/home",
        component: () => import("../views/Home.vue")
    },
    {
        path: "/Home",
        redirect: "/home"
    },

    {
        path: "/login",
        component: () => import("../views/Login.vue")
    },
    {
        path: "/Login",
        redirect: "/login"
    },

    {
        path: "/register",
        component: () => import("../views/Register.vue")
    },
    {
        path: "/Register",
        redirect: "/register"
    },

    {
        path: "/admin",
        component: () => import("../views/Admin.vue")
    },
    {
        path: "/Admin",
        redirect: "/admin"
    },

    {
        path: "/staff",
        component: () => import("../views/Staff.vue")
    },
    {
        path: "/Staff",
        redirect: "/staff"
    },

    {
        path: "/add_staff",
        component: () => import("../views/AddStaff.vue")
    },
    {
        path: "/AddStaff",
        redirect: "/add_staff"
    },

    {
        path: "/add_trek",
        component: () => import("../views/AddTrek.vue")
    },
    {
        path: "/AddTrek",
        redirect: "/add_trek"
    },

    // =========================
    // Trekker Routes
    // =========================

    {
        path: "/trekker",
        component: () => import("../views/Trekker.vue")
    },

    {
        path: "/my_bookings",
        component: () => import("../views/MyBookings.vue")
    },

    

    {
        path: "/profile",
        component: () => import("../views/Profile.vue")
     },

  

    {
        path: "/trek/:id",
         component: () => import("../views/TrekDetails.vue")
     }

];

const router = createRouter({
    history: createWebHistory(),
    routes
});

router.beforeEach((to, from, next) => {

    const token = localStorage.getItem("token");

    const role = getRole();

    const adminRoutes = [
        "/admin",
        "/add_staff",
        "/add_trek"
    ];

    const staffRoutes = [
        "/staff"
    ];

    const userRoutes = [
        "/trekker",
        "/my_bookings",
        "/profile"
    ];

    // =========================
    // Admin Routes
    // =========================

    if (adminRoutes.includes(to.path) && role !== "admin") {

        if (!token) {
            next("/login");
        } else {
            next("/home");
        }

        return;

    }

    // =========================
    // Staff Routes
    // =========================

    if (staffRoutes.includes(to.path) && role !== "staff") {

        if (!token) {
            next("/login");
        } else {
            next("/home");
        }

        return;

    }

    // =========================
    // User Routes
    // =========================

    if (
        userRoutes.includes(to.path) ||
        to.path.startsWith("/trek/")
    ) {

        if (!token) {
            next("/login");
            return;
        }

        if (role !== "user") {
            next("/home");
            return;
        }

    }

    next();

});

export default router;