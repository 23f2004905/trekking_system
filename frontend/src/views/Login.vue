<template>
    <div>
        <h1>Login Page</h1>

        <div>
            <input v-model="username" placeholder = "Username">
            <input v-model="password" placeholder = "Password">
            <button @click = "login">Login</button>
            {{ message }}
            {{username}}
            {{ password}} 
        </div>
    </div>
</template>

<script>
export default{
    data(){
        return {
            username: " ",
            password: " ",
            message: " "
        };
    },
    methods: {
        async login() {
            try {
                console.log('try blcock hit`')
                const response = await fetch("http://127.0.0.1:5000/login", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    username: this.username,
                    password: this.password
                })
        });
        const data = await response.json();
        if (response.ok) {
            if (data.user.role === "admin") {
                this.$router.push("/admin");
            } else if (data.user.role === "user") {
                this.$router.push("/user");
            } else if (data.user.role === "coordinator") {
                this.$router.push("/coordinator");
            }
        }else {
            this.message = data.error;
        }
    }catch (error) {
        console.error(error);
        this.message = "Server error";
    }
}
}
};
</script>
