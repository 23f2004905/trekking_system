import { createRouter, createWebHistory } from "vue-router"
import { getRole } from "../api"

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
        path: "/staff",
        component: () => import("../views/Staff.vue")
    },
    {
        path: "/Staff",
        redirect: "/staff"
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
    {
        path: "/Home",
        redirect: "/home"
    }

]

const router = createRouter({
    history: createWebHistory(),
    routes
})

router.beforeEach((to, from, next) => {

    const token = localStorage.getItem("token");

    const role = getRole();

    const adminRoutes = ["/admin", "/add_staff", "/add_trek"];

    const staffRoutes = ["/staff"];

    const userRoutes = ["/dashboard"];

    if (adminRoutes.includes(to.path) && role !== "admin") {

        if (!token) {
            next("/login");
        } else {
            next("/home");
        }

        return;

    }

    if (staffRoutes.includes(to.path) && role !== "staff") {

        if (!token) {
            next("/login");
        } else {
            next("/home");
        }

        return;

    }

    if (userRoutes.includes(to.path)) {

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

export default router
