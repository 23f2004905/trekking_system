import { createRouter, createWebHistory } from "vue-router"

const routes = [

    {
        path: "/",
        component: () => import("../views/Home.vue")
    },
    {
        path: "/Login",
        component: () => import("../views/Login.vue")
    },
    {
        path: "/Register",
        component: () => import("../views/Register.vue")
    },
    {
        path: "/Admin",
        component: () => import("../views/Admin.vue")
    },
    {
        path: "/AddStaff",
        component: () => import("../views/AddStaff.vue")
    }
     
   
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router