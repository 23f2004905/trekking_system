<template>
  <div class="landing-page">
    <!-- ================= NAVBAR ================= -->
    <nav class="navbar">
      <RouterLink to="/" class="logo">
        <i class="bi bi-signpost-2-fill"></i>
        Trailscape
      </RouterLink>
      <ul class="nav-links">
        <li>
          <a href="#">Home</a>
        </li>
        <li>
          <a href="#about">About</a>
        </li>
        <li>
          <a href="#categories">Categories</a>
        </li>
        <li>
          <a href="#featured">Treks</a>
        </li>
        <li>
          <a href="#contact">Contact</a>
        </li>
      </ul>

      <div class="nav-buttons">
        <RouterLink to="/login" class="login-btn">Login</RouterLink>
        <RouterLink to="/register" class="register-btn">Register</RouterLink>
      </div>
    </nav>

    <!-- ================= HERO ================= -->
    <section class="hero">
      <div class="hero-left">
        <span class="hero-tag">EXPLORE • DISCOVER • BELONG</span>
        <h1>
          Trails that stay
          <br />with you long
          <br />after the summit.
        </h1>
        <p>
          Discover breathtaking trekking routes,
          peaceful forests,
          scenic valleys,
          and unforgettable adventures with Trailscape.
        </p>

        <div class="hero-buttons">
          <RouterLink to="/treks" class="primary-btn">Explore Treks</RouterLink>

          <RouterLink to="/register" class="secondary-btn">Register Now</RouterLink>
        </div>
      </div>

      <div class="hero-right">
        <img :src="heroImage" class="hero-image" />
        <div class="featured-card">
          <span class="featured-tag">⭐ Featured Trek</span>
          <h3>Valley Explorer</h3>
          <p>Easy • 3 Days</p>
          <div class="rating">
            ★★★★★
            <span>4.9 (180 Reviews)</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= STATS ================= -->
    <section class="stats">
      <div class="stats-box">
        <div class="stat-item">
          <i class="bi bi-map"></i>
          <h2>500+</h2>
          <span>Trekking Routes</span>
        </div>
        <div class="stat-item">
          <i class="bi bi-people-fill"></i>
          <h2>10K+</h2>
          <span>Happy Trekkers</span>
        </div>
        <div class="stat-item">
          <i class="bi bi-person-workspace"></i>
          <h2>80+</h2>
          <span>Expert Guides</span>
        </div>
        <div class="stat-item">
          <i class="bi bi-globe2"></i>
          <h2>25+</h2>
          <span>Locations</span>
        </div>
      </div>
    </section>

    <!-- ================= WHY TRAILSCAPE ================= -->
    <section id="about" class="why-section">
      <div class="section-heading">
        <span>WHY TRAILSCAPE</span>
        <h2>Adventure begins with the right companion.</h2>
        <p>
          Trailscape helps trekkers discover amazing destinations,
          connect with experienced guides and enjoy safe adventures.
        </p>
      </div>
      <div class="feature-grid">
        <div class="feature-card">
          <div class="icon-box">
            <i class="bi bi-tree-fill"></i>
          </div>
          <h3>Nature First</h3>
          <p>
            Explore forests, valleys,
            rivers and breathtaking trails.
          </p>
        </div>

        <div class="feature-card">
          <div class="icon-box">
            <i class="bi bi-shield-check"></i>
          </div>
          <h3>Safety</h3>
          <p>
            Every trek is monitored
            by experienced trek leaders.
          </p>
        </div>

        <div class="feature-card">
          <div class="icon-box">
            <i class="bi bi-people-fill"></i>
          </div>
          <h3>Community</h3>
          <p>
            Meet passionate trekkers
            and create lifelong memories.
          </p>
        </div>

        <div class="feature-card">
          <div class="icon-box">
            <i class="bi bi-geo-alt-fill"></i>
          </div>
          <h3>Destinations</h3>
          <p>
            Discover beautiful trekking
            locations across India.
          </p>
        </div>
      </div>
    </section>

    <!-- ================= POPULAR CATEGORIES ================= -->
    <section id="categories" class="categories-section">
      <div class="section-heading">
        <span>POPULAR CATEGORIES</span>
        <h2>Find your perfect adventure</h2>
      </div>

      <div class="category-grid">
        <div class="category-card">
          <img :src="easyImage" alt="Easy Trek" />
          <div class="category-overlay">
            <span class="difficulty easy">Easy</span>
            <h3>Easy Treks</h3>
            <p>
              Gentle trails for beginners
              and families.
            </p>
          </div>
        </div>
        <!-- Moderate -->
        <div class="category-card">
          <img :src="moderateImage" alt="Moderate Trek" />
          <div class="category-overlay">
            <span class="difficulty moderate">Moderate</span>
            <h3>Moderate Treks</h3>
            <p>
              Scenic adventures with
              rewarding challenges.
            </p>
          </div>
        </div>
        <!-- Hard -->
        <div class="category-card">
          <img :src="hardImage" alt="Hard Trek" />
          <div class="category-overlay">
            <span class="difficulty hard">Hard</span>
            <h3>Hard Treks</h3>
            <p>
              High altitude expeditions
              for experienced trekkers.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= FEATURED TREKS ================= -->
    <section id="featured" class="featured-section">
      <div class="section-heading">
        <span>FEATURED TREKS</span>
        <h2>Choose Your Next Adventure</h2>
        <p>Carefully curated trekking experiences for every explorer.</p>
      </div>
      <div class="trek-grid">
        <!-- Everest -->
        <div class="trek-card">
          <img :src="everestImage" alt="Everest" />
          <div class="trek-content">
            <span class="badge hard">Hard</span>
            <h3>Everest Base Camp</h3>
            <div class="trek-details">
              <span>
                <i class="bi bi-geo-alt-fill"></i>
                Nepal
              </span>
              <span>
                <i class="bi bi-clock"></i>
                12 Days
              </span>
            </div>
            <div class="trek-footer">
              <span class="rating">⭐ 4.9</span>
              <span class="price">₹45,000</span>
            </div>
            <RouterLink to="/login" class="view-btn">View Details</RouterLink>
          </div>
        </div>
        <!-- Annapurna -->
        <div class="trek-card">
          <img :src="annapurnaImage" alt="Annapurna" />
          <div class="trek-content">
            <span class="badge moderate">Moderate</span>
            <h3>Annapurna Circuit</h3>
            <div class="trek-details">
              <span>
                <i class="bi bi-geo-alt-fill"></i>
                Nepal
              </span>
              <span>
                <i class="bi bi-clock"></i>
                8 Days
              </span>
            </div>
            <div class="trek-footer">
              <span class="rating">⭐ 4.8</span>
              <span class="price">₹28,000</span>
            </div>
            <RouterLink to="/login" class="view-btn">View Details</RouterLink>
          </div>
        </div>
        <!-- Valley -->
        <div class="trek-card">
          <img :src="valleyImage" alt="Valley" />
          <div class="trek-content">
            <span class="badge easy">Easy</span>
            <h3>Valley Explorer</h3>

            <div class="trek-details">
              <span>
                <i class="bi bi-geo-alt-fill"></i>
                India
              </span>

              <span>
                <i class="bi bi-clock"></i>
                3 Days
              </span>
            </div>

            <div class="trek-footer">
              <span class="rating">⭐ 4.7</span>
              <span class="price">₹9,999</span>
            </div>

            <RouterLink to="/login" class="view-btn">View Details</RouterLink>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= HOW IT WORKS ================= -->
    <section class="steps-section">
      <div class="section-heading">
        <span>HOW IT WORKS</span>
        <h2>Your Journey Starts Here</h2>
      </div>

      <div class="steps-grid">
        <div class="step-card">
          <div class="step-number">1</div>
          <i class="bi bi-person-plus-fill"></i>
          <h3>Register</h3>
          <p>Create your Trailscape account.</p>
        </div>

        <div class="step-card">
          <div class="step-number">2</div>
          <i class="bi bi-search"></i>
          <h3>Explore</h3>
          <p>Browse available trekking routes.</p>
        </div>

        <div class="step-card">
          <div class="step-number">3</div>
          <i class="bi bi-calendar-check-fill"></i>
          <h3>Book Trek</h3>
          <p>Reserve your preferred adventure.</p>
        </div>

        <div class="step-card">
          <div class="step-number">4</div>
          <i class="bi bi-backpack-fill"></i>
          <h3>Start Trekking</h3>
          <p>Pack your bag and enjoy nature.</p>
        </div>
      </div>
    </section>

    <!-- ================= TESTIMONIALS ================= -->
    <section class="testimonial-section">
      <div class="section-heading">
        <span>TESTIMONIALS</span>
        <h2>Stories From Our Trekkers</h2>
        <p>Thousands of adventure lovers have trusted Trailscape for unforgettable trekking experiences.</p>
      </div>
      <div class="testimonial-grid">
        <!-- Card 1 -->
        <div class="testimonial-card">
          <div class="testimonial-top">
            <img src="https://i.pravatar.cc/100?img=12" alt="user" />
            <div>
              <h4>Vani Sharma</h4>
              <span>Mumbai</span>
            </div>
          </div>
          <p>
            "The entire trekking experience was perfectly organized.
            The guides were professional and the scenery was unforgettable."
          </p>
          <div class="stars">⭐⭐⭐⭐⭐</div>
        </div>

        <!-- Card 2 -->
        <div class="testimonial-card">
          <div class="testimonial-top">
            <img src="https://i.pravatar.cc/100?img=32" alt="user" />
            <div>
              <h4>Priyal Mehta</h4>
              <span>Pune</span>
            </div>
          </div>
          <p>
            "Booking was simple, everything was managed smoothly,
            and the trek leaders were extremely supportive."
          </p>
          <div class="stars">⭐⭐⭐⭐⭐</div>
        </div>

        <!-- Card 3 -->
        <div class="testimonial-card">
          <div class="testimonial-top">
            <img src="https://i.pravatar.cc/100?img=15" alt="user" />
            <div>
              <h4>Aman Verma</h4>
              <span>Delhi</span>
            </div>
          </div>
          <p>
            "Trailscape made my first trek memorable.
            I can't wait to book another adventure."
          </p>
          <div class="stars">⭐⭐⭐⭐⭐</div>
        </div>
      </div>
    </section>

    <!-- ================= CALL TO ACTION ================= -->
    <section class="cta-section">
      <div class="cta-content">
        <div class="cta-left">
          <span>READY FOR YOUR NEXT ADVENTURE?</span>
          <h2>The Mountains Are Waiting.</h2>
          <p>
            Explore breathtaking trails, meet fellow adventurers,
            and create unforgettable memories with Trailscape.
          </p>
        </div>
        <div class="cta-right">
          <RouterLink to="/register" class="cta-btn">Start Your Journey</RouterLink>
        </div>
      </div>
    </section>

    <!-- ================= FOOTER ================= -->
    <footer id="contact" class="footer">
      <div class="footer-container">
        <!-- Logo -->
        <div class="footer-col">
          <h2>Trailscape</h2>
          <p>
            Your trusted trekking companion for exploring
            forests, valleys, hills and unforgettable adventures.
          </p>
        </div>

        <!-- Links -->
        <div class="footer-col">
          <h3>Quick Links</h3>
          <a href="#">Home</a>
          <a href="#about">About</a>
          <a href="#categories">Categories</a>
          <a href="#featured">Treks</a>
          <a href="#contact">Contact</a>
        </div>

        <!-- Contact -->
        <div class="footer-col">
          <h3>Contact</h3>
          <p>📧 support@trailscape.com</p>
          <p>📞 +91 98765 43210</p>
          <p>🏢 123 Trekker's Lane, Adventure City, India</p>
        </div>

        <!-- Social -->
        <div class="footer-col">
          <h3>Follow Us</h3>
          <div class="social-icons">
            <a href="#">
              <i class="bi bi-facebook"></i>
            </a>
            <a href="#">
              <i class="bi bi-instagram"></i>
            </a>
            <a href="#">
              <i class="bi bi-twitter-x"></i>
            </a>
            <a href="#">
              <i class="bi bi-youtube"></i>
            </a>
          </div>
        </div>
      </div>
      <hr />
      <div class="copyright">© 2026 Trailscape. All Rights Reserved.</div>
    </footer>
  </div>
</template>

<script setup>
import heroImage from "../assets/images/hero.jpg";
import easyImage from "../assets/images/easy.jpg";
import moderateImage from "../assets/images/moderate.jpg";
import hardImage from "../assets/images/hard.jpg";
import everestImage from "../assets/images/everest.jpg";
import annapurnaImage from "../assets/images/annapurna.jpg";
import valleyImage from "../assets/images/valley.jpg";
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  font-family: "Poppins", sans-serif;
  background: #f8f8f4;
  color: #1f2937;
}

a {
  text-decoration: none;
}

img {
  display: block;
  width: 100%;
}

.landing-page {
  width: 100%;
  overflow-x: hidden;
}

.navbar {
  width: 92%;
  height: 80px;
  margin: 25px auto;
  padding: 0 40px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: rgba(255, 255, 255, 0.82);
  backdrop-filter: blur(16px);
  border-radius: 18px;
  position: sticky;
  top: 18px;
  z-index: 999;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
}

.logo {
  font-size: 32px;
  font-weight: 700;
  color: #264d36;
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo i {
  color: #c7a54b;
}

.nav-links {
  list-style: none;
  display: flex;
  gap: 35px;
}

.nav-links a {
  color: #35523f;
  font-weight: 500;
  transition: 0.3s;
}

.nav-links a:hover {
  color: #c7a54b;
}

.nav-buttons {
  display: flex;
  gap: 15px;
}

.login-btn {
  color: #35523f;
  font-weight: 600;
  padding: 12px 24px;
  border-radius: 40px;
  transition: 0.3s;
}

.login-btn:hover {
  background: #eef3ef;
}

.register-btn {
  background: #c7a54b;
  color: white;
  padding: 12px 28px;
  border-radius: 40px;
  font-weight: 600;
  transition: 0.3s;
}

.register-btn:hover {
  background: #b89231;
}

.hero {
  width: 92%;
  margin: 40px auto;
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 70px;
  align-items: center;
}

.hero-left {
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.hero-tag {
  display: inline-block;
  width: max-content;
  background: #f5efe0;
  color: #b89231;
  padding: 10px 22px;
  border-radius: 30px;
  font-size: 13px;
  letter-spacing: 2px;
  font-weight: 600;
}

.hero-left h1 {
  margin-top: 28px;
  font-size: 64px;
  line-height: 1.15;
  color: #264d36;
  font-weight: 700;
}

.hero-left p {
  margin-top: 25px;
  font-size: 18px;
  color: #6b7280;
  line-height: 1.9;
  max-width: 560px;
}

.hero-buttons {
  display: flex;
  gap: 20px;
  margin-top: 40px;
}

.primary-btn {
  background: #264d36;
  color: white;
  padding: 16px 36px;
  border-radius: 50px;
  font-weight: 600;
  transition: 0.35s;
}

.primary-btn:hover {
  background: #1e3d2b;
  transform: translateY(-3px);
}

.secondary-btn {
  border: 2px solid #264d36;
  color: #264d36;
  padding: 16px 36px;
  border-radius: 50px;
  transition: 0.35s;
  font-weight: 600;
}

.secondary-btn:hover {
  background: #264d36;
  color: white;
}

.hero-right {
  position: relative;
}

.hero-image {
  height: 650px;
  object-fit: cover;
  border-radius: 30px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.12);
}

.featured-card {
  position: absolute;
  bottom: 35px;
  left: -40px;
  width: 280px;
  background: white;
  border-radius: 22px;
  padding: 22px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.12);
}

.featured-tag {
  display: inline-block;
  background: #edf7ef;
  color: #2e7d32;
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 13px;
}

.featured-card h3 {
  margin-top: 12px;
  color: #264d36;
}

.featured-card p {
  color: #777;
  margin: 10px 0;
}

.rating {
  color: #f4b400;
  font-size: 15px;
}

.rating span {
  color: #555;
  margin-left: 8px;
}

.stats {
  width: 92%;
  margin: 70px auto;
}

.stats-box {
  background: white;
  border-radius: 28px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  padding: 45px;
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.08);
}

.stat-item {
  text-align: center;
}

.stat-item i {
  font-size: 38px;  
  color: #c7a54b;
}

.stat-item h2 {
  margin-top: 15px;
  font-size: 42px;
  color: #264d36;
}

.stat-item span {
  color: #7a7a7a;
  font-size: 15px;
}

.section-heading {
  width: 92%;
  margin: 0 auto 60px;
  text-align: center;
}

.section-heading span {
  display: inline-block;
  padding: 8px 18px;
  background: #f5efe0;
  color: #c7a54b;
  border-radius: 25px;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 2px;
  margin-bottom: 18px;
}

.section-heading h2 {
  font-size: 42px;
  color: #264d36;
  margin-bottom: 18px;
}

.section-heading p {
  max-width: 700px;
  margin: auto;
  color: #6b7280;
  line-height: 1.8;
  font-size: 17px;
}

.why-section {
  width: 92%;
  margin: 100px auto;
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 28px;
}

.feature-card {
  background: white;
  padding: 35px 28px;
  border-radius: 22px;
  text-align: center;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.06);
  transition: 0.35s;
}

.feature-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.1);
}

.icon-box{
  width:90px;
  height:90px;
  margin:auto;
  border-radius:50%;
  display:flex;
  justify-content:center;
  align-items:center;
  background:linear-gradient(
    135deg,
    #EAF7ED,
    #D8F0DF
  );

  box-shadow:
    0 10px 25px rgba(46,125,50,.18),
    inset 0 2px 6px rgba(255,255,255,.8);
    transition:all .4s ease;
}

.icon-box i{
  font-size:38px;
  color:#2E7D32;
  transition:.4s;
}

.feature-card h3 {
  margin-top: 25px;
  color: #264d36;
  font-size: 22px;
}

.feature-card p {
  margin-top: 15px;
  color: #6b7280;
  line-height: 1.8;
}

.feature-card{
  position:relative;
  overflow:hidden;
}

.feature-card::before{
  content:"";
  position:absolute;
  left:0;
  top:0;
  width:100%;
  height:5px;
  background:#C7A54B;
  transform:scaleX(0);
  transition:.4s;
}

.feature-card:hover::before{
  transform:scaleX(1);
}

.feature-card:hover{
  transform:translateY(-10px);
  box-shadow:0 20px 40px rgba(0,0,0,.12);
}

.feature-card:hover .icon-box{
  transform:translateY(-6px) scale(1.08);
  background:linear-gradient(
    135deg,
    #2E7D32,
    #4CAF50
  );
}

.feature-card:hover .icon-box i{
  color:white;
}

.categories-section {
  width: 92%;
  margin: 110px auto;
}

.category-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 30px;
}

.category-card {
  position: relative;
  overflow: hidden;
  border-radius: 24px;
  cursor: pointer;
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
}

.category-card img {
  width: 100%;
  height: 420px;
  object-fit: cover;
  transition: 0.5s;
}

.category-card:hover img {
  transform: scale(1.08);
}

.category-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.75), rgba(0, 0, 0, 0.15));
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  padding: 28px;
}

.category-overlay h3 {
  color: white;
  font-size: 28px;
  margin-top: 12px;
}

.category-overlay p {
  color: #eeeeee;
  margin-top: 10px;
  line-height: 1.7;
}

.difficulty {
  width: max-content;
  padding: 8px 18px;
  border-radius: 30px;
  font-size: 13px;
  color: white;
  font-weight: 600;
}

.easy {
  background: #43a047;
}

.moderate {
  background: #fb8c00;
}

.hard {
  background: #d32f2f;
}

.category-card:hover .category-overlay {
  background: linear-gradient(
    to top,
    rgba(38, 77, 54, 0.85),
    rgba(0, 0, 0, 0.18)
  );
}

@media (max-width: 992px) {
  .feature-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .category-grid {
    grid-template-columns: 1fr;
  }

  .category-card img {
    height: 380px;
  }
}

@media (max-width: 768px) {
  .section-heading h2 {
    font-size: 34px;
  }

  .feature-grid {
    grid-template-columns: 1fr;
  }

  .category-card img {
    height: 320px;
  }
}

.featured-section {
  width: 92%;
  margin: 120px auto;
}

.trek-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 35px;
}

.trek-card {
  background: white;
  border-radius: 25px;
  overflow: hidden;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.08);
  transition: 0.35s;
}

.trek-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 20px 45px rgba(0, 0, 0, 0.14);
}

.trek-card img {
  width: 100%;
  height: 260px;
  object-fit: cover;
  transition: 0.4s;
}

.trek-card:hover img {
  transform: scale(1.05);
}

.trek-content {
  padding: 25px;
}

.trek-content h3 {
  margin-top: 18px; 
  font-size: 26px;
  color: #264d36;
}

.trek-details {
  display: flex;
  justify-content: space-between;
  margin: 18px 0;
  color: #6b7280;
  font-size: 15px;
}

.trek-details span {
  display: flex;
  align-items: center;
  gap: 6px;
}

.trek-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 18px 0;
}

.rating {
  color: #f4b400;
  font-weight: 600;
}

.price {
  color: #2e7d32;
  font-size: 22px;
  font-weight: 700;
}

.view-btn {
  width: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 15px;
  margin-top: 15px;
  background: #264d36;
  color: white;
  border-radius: 14px;
  transition: 0.3s;
  font-weight: 600;
}

.view-btn:hover {
  background: #1e3d2b;
}

.badge {
  display: inline-block;
  padding: 8px 16px;
  border-radius: 25px;
  color: white;
  font-size: 13px;
  font-weight: 600;
}

.badge.easy {
  background: #43a047;
}

.badge.moderate {
  background: #fb8c00;
}

.badge.hard {
  background: #d32f2f;
}

.steps-section {
  width: 92%;
  margin: 130px auto;
}

.steps-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 30px;
}

.step-card {
  background: white;
  border-radius: 22px;
  padding: 35px 28px;
  text-align: center;
  position: relative;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.06);
  transition: 0.35s;
}

.step-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 18px 35px rgba(0, 0, 0, 0.1);
}

.step-number {
  position: absolute;
  top: -18px;
  left: 50%;
  transform: translateX(-50%);
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: #264d36;
  color: white;
  display: flex;
  justify-content: center;
  align-items: center;
  font-weight: 700;
}

.step-card i {
  margin-top: 20px;
  font-size: 45px;
  color: #c7a54b;
}

.step-card h3 {
  margin-top: 20px;
  color: #264d36;
  font-size: 22px;
}

.step-card p {
  margin-top: 15px;
  color: #6b7280;
  line-height: 1.8;
}

@media (max-width: 1100px) {
  .trek-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .steps-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .trek-grid {
    grid-template-columns: 1fr;
  }

  .steps-grid {
    grid-template-columns: 1fr;
  }

  .trek-card img {
    height: 230px;
  }
}

.testimonial-section {
  width: 92%;
  margin: 120px auto;
}

.testimonial-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 30px;
}

.testimonial-card {
  background: white;
  padding: 35px;
  border-radius: 24px;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.06);
  transition: 0.35s;
}

.testimonial-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.12);
}

.testimonial-top {
  display: flex;
  align-items: center;
  gap: 18px;
  margin-bottom: 20px;
}

.testimonial-top img {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  object-fit: cover;
}

.testimonial-top h4 {
  color: #264d36;
  font-size: 20px;
}

.testimonial-top span {
  color: #777;
  font-size: 14px;
}

.testimonial-card p {
  color: #666;
  line-height: 1.8;
  margin-bottom: 20px;
}

.stars {
  color: #f4b400;
  font-size: 20px;
}

.cta-section {
  width: 92%;
  margin: 130px auto;
  background: linear-gradient(135deg, #264d36, #3b6a4c);
  border-radius: 30px;
  padding: 70px;
  color: white;
}

.cta-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 50px;
}

.cta-left span {
  color: #e8d6a5;
  letter-spacing: 2px;
  font-size: 14px;
}

.cta-left h2 {
  margin: 18px 0;
  font-size: 52px;
}

.cta-left p {
  max-width: 600px;
  color: #f3f3f3;
  line-height: 1.8;
}

.cta-btn {
  background: #c7a54b;
  color: white;
  padding: 18px 40px;
  border-radius: 50px;
  font-weight: 600;
  transition: 0.35s;
}

.cta-btn:hover {
  background: #b79233;
  transform: translateY(-3px);
}

.footer {
  background: #1e3226;
  color: white;
  margin-top: 120px;
  padding: 80px 8% 30px;
}

.footer-container {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1fr;
  gap: 50px;
}

.footer-col h2 {
  color: white;
  margin-bottom: 18px;
}

.footer-col h3 {
  margin-bottom: 18px;
  color: #e8d6a5;
}

.footer-col p {
  color: #c8c8c8;
  line-height: 1.8;
}

.footer-col a {
  display: block;
  margin-bottom: 12px;
  color: #d8d8d8;
  transition: 0.3s;
}

.footer-col a:hover {
  color: #c7a54b;
}

.social-icons {
  display: flex;
  gap: 15px;
  margin-top: 20px;
}

.social-icons a {
  width: 45px;
  height: 45px;
  background: #2f4e3a;
  border-radius: 50%;
  display: flex;
  justify-content: center;
  align-items: center;
  color: white;
  font-size: 18px;
  transition: 0.3s;
}

.social-icons a:hover {
  background: #c7a54b;
}

.footer hr {
  border: none;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  margin: 50px 0 25px;
}

.copyright {
  text-align: center;
  color: #bbbbbb;
}

.feature-card,
.category-card,
.trek-card,
.step-card,
.testimonial-card {
  transition: all 0.35s ease;
}

.primary-btn,
.secondary-btn,
.register-btn,
.login-btn,
.view-btn,
.cta-btn {
  transition: all 0.3s ease;
}

@media (max-width: 1100px) {
  .testimonial-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .footer-container {
    grid-template-columns: repeat(2, 1fr);
  }

  .cta-content {
    flex-direction: column;

    align-items: flex-start;
  }
}

@media (max-width: 768px) {
  .testimonial-grid {
    grid-template-columns: 1fr;
  }

  .footer-container {
    grid-template-columns: 1fr;

    text-align: center;
  }

  .social-icons {
    justify-content: center;
  }

  .cta-section {
    padding: 45px 30px;
  }

  .cta-left h2 {
    font-size: 36px;
  }

  .cta-btn {
    display: inline-block;

    margin-top: 20px;
  }
}

@media (max-width: 576px) {
  .section-heading h2 {
    font-size: 30px;
  }

  .hero-left h1 {
    font-size: 42px;
  }

  .hero-left p {
    font-size: 16px;
  }

  .stats-box {
    grid-template-columns: 1fr 1fr;
    gap: 25px;
    padding: 30px;
  }

  .stat-item h2 {
    font-size: 32px;
  }

  .navbar {
    padding: 18px;
  }

  .logo {
    font-size: 26px;
  }
}
</style>