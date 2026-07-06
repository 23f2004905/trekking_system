<template>
    <div>
        <h1>Admin Page</h1>

        <button @click = "addStaff">Add Staff</button>
    </div>
</template>
<script>
export default {
    name: "Admin",
    methods: {
        addStaff() {
            this.$router.push("/AddStaff");
        }
    }
};

</script>