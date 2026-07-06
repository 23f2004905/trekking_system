<template>
    <div>
        <h1>Register Page</h1>

        <div>
            <input v-model="username"
                type="text"
                placeholder="Username"
            />

            <input
                v-model="email"
                type="email"
                placeholder="Email"
            />

            <input
                v-model="password"
                type="password"
                placeholder="Password"
            />

            <button @click="register">
                Register
            </button>
        </div>

        <br>

        <div v-if="message" >
            {{ message }}
        </div>

        <div v-if="error" >
            {{ error }}
        </div>
    </div>
</template>

<script>
export default {
    name: "Register",

    data() {
        return {
            username: "",
            email: "",
            password: "",

            message: "",
            error: ""
        };
    },

    methods: {
        async register() {
            try {
                const response = await fetch("http://localhost:5000/register", {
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

                const result = await response.json();

                if (response.ok) {

                    this.message = result.message;

                    this.username = "";
                    this.email = "";
                    this.password = "";

                } else {
                    this.error = result.error;
                }

            } catch (err) {
                console.error(err);
                this.error = "Unable to connect to the server.";
            }
        }
    }
};
</script>

