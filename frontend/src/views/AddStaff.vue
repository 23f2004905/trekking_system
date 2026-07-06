<template>
    <div>
        <h1>Add Staff</h1>
        <div>
            <input v-model="username" placeholder="Username" />
            <input v-model="email" placeholder="Email" />
            <input v-model="password" placeholder="Password" type="password" />
            <button @click="addStaff">Add Staff</button>
            {{ data }}
        </div>

    </div>
</template>

<script>
export default {
    name: "AddStaff",
    data() {
        return {
            username: "",
            email: "",
            password: "",
            data: ""
        }
    },
    methods: {
        async addStaff() {
            // Add staff logic here
            
                const response = await fetch("http://localhost:5000/add_staff", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    username: this.username,
                    email: this.email,
                    password: this.password
                })
            });
            if (response.ok) {
                const data = await response.json();
                console.log("Staff added successfully:", data);
                this.data = data;
                
            } else {
                const errorData = await response.json();
                console.error("Error adding staff:", errorData);
                // Optionally, you can show an error message here
            }
            
        }
    }
}
</script>