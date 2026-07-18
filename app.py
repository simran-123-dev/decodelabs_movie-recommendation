import pandas as pd
import streamlit as st
import time


# ------------------------------------------------------------
# Page setup
# ------------------------------------------------------------
st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
)


# ------------------------------------------------------------
# Custom Netflix-inspired CSS styling
# ------------------------------------------------------------
st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(229, 9, 20, 0.22), transparent 32rem),
                linear-gradient(180deg, #050505 0%, #111111 48%, #050505 100%);
            color: #ffffff;
        }

        .block-container {
            padding-top: 2.5rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }

        h1, h2, h3, p, label, span {
            color: #ffffff;
        }

        .hero {
            position: relative;
            overflow: hidden;
            padding: 3.2rem 2rem 2.4rem 2rem;
            border-radius: 8px;
            background:
                linear-gradient(90deg, rgba(5, 5, 5, 0.94) 0%, rgba(5, 5, 5, 0.78) 50%, rgba(5, 5, 5, 0.94) 100%),
                url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?auto=format&fit=crop&w=1600&q=80");
            background-size: cover;
            background-position: center;
            box-shadow: inset 0 0 120px rgba(0, 0, 0, 0.95);
        }

        .hero::after {
            content: "🎬  🍿  ⭐  🎭  🎞  📽  🎬  🍿  ⭐  🎭";
            position: absolute;
            inset: auto -2rem 1rem auto;
            max-width: 520px;
            color: rgba(255, 255, 255, 0.11);
            font-size: 3.5rem;
            line-height: 1.5;
            filter: blur(1px);
            pointer-events: none;
        }

        .hero-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.45rem 0.85rem;
            border: 1px solid rgba(229, 9, 20, 0.55);
            border-radius: 999px;
            background: rgba(229, 9, 20, 0.12);
            color: #ffffff;
            font-size: 0.95rem;
            font-weight: 700;
            margin-bottom: 1.2rem;
        }

        .hero-title {
            font-size: clamp(2.4rem, 6vw, 5.2rem);
            line-height: 1;
            font-weight: 900;
            margin: 0;
            letter-spacing: 0;
        }

        .hero-title span {
            color: #E50914;
        }

        .subtitle {
            color: #f5f5f5;
            font-size: 1.35rem;
            font-weight: 600;
            margin-top: 1rem;
            margin-bottom: 1rem;
        }

        .intro {
            color: #d7d7d7;
            max-width: 780px;
            font-size: 1.02rem;
            line-height: 1.75;
        }

        .section-title {
            font-size: 1.45rem;
            font-weight: 800;
            margin: 1rem 0 0.6rem 0;
        }

        div[data-testid="stSidebar"] {
            background: #070707;
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }

        div[data-testid="stSidebar"] h1,
        div[data-testid="stSidebar"] h2,
        div[data-testid="stSidebar"] h3,
        div[data-testid="stSidebar"] p,
        div[data-testid="stSidebar"] span {
            color: #ffffff;
        }

        .sidebar-box {
            padding: 1rem;
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 8px;
            background: rgba(255, 255, 255, 0.04);
            margin-bottom: 1rem;
        }

        .metric-strip {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 1rem;
            margin: 1.4rem 0;
        }

        .metric-card {
            background: rgba(255, 255, 255, 0.055);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 8px;
            padding: 1rem;
        }

        .metric-card strong {
            display: block;
            color: #E50914;
            font-size: 1.8rem;
            line-height: 1.1;
        }

        .movie-card {
            min-height: 430px;
            padding: 1.15rem;
            border-radius: 8px;
            background: linear-gradient(145deg, rgba(32, 32, 32, 0.96), rgba(13, 13, 13, 0.98));
            border: 1px solid rgba(255, 255, 255, 0.10);
            box-shadow: 0 18px 38px rgba(0, 0, 0, 0.35);
            margin-bottom: 1rem;
            transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
        }

        .movie-card:hover {
            transform: scale(1.03);
            border-color: rgba(229, 9, 20, 0.70);
            box-shadow: 0 20px 44px rgba(229, 9, 20, 0.28);
        }

        .poster {
            min-height: 170px;
            border-radius: 7px;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 1rem;
            background:
                linear-gradient(145deg, rgba(229, 9, 20, 0.82), rgba(20, 20, 20, 0.95)),
                repeating-linear-gradient(90deg, transparent 0 12px, rgba(255, 255, 255, 0.10) 12px 14px);
            box-shadow: inset 0 0 50px rgba(0, 0, 0, 0.36);
        }

        .poster span {
            display: block;
            color: #ffffff;
            font-size: 1.05rem;
            font-weight: 900;
            line-height: 1.35;
            text-transform: uppercase;
        }

        .poster small {
            display: block;
            color: #f1f1f1;
            margin-top: 0.45rem;
            font-size: 0.8rem;
            font-weight: 700;
        }

        .movie-card h3 {
            margin: 0 0 0.8rem 0;
            color: #ffffff;
            font-size: 1.2rem;
            line-height: 1.3;
        }

        .movie-meta {
            color: #e6e6e6;
            line-height: 1.75;
            font-size: 0.95rem;
        }

        .movie-desc {
            color: #cfcfcf;
            margin-top: 0.8rem;
            line-height: 1.6;
            font-size: 0.94rem;
        }

        div.stButton > button {
            width: 100%;
            background: #E50914;
            color: #ffffff;
            border: 0;
            border-radius: 6px;
            padding: 0.9rem 1rem;
            font-size: 1.05rem;
            font-weight: 800;
            transition: 0.2s ease;
        }

        div.stButton > button:hover {
            background: #ff1420;
            color: #ffffff;
            transform: translateY(-2px) scale(1.01);
            box-shadow: 0 12px 26px rgba(229, 9, 20, 0.32);
        }

        .footer {
            color: #d0d0d0;
            text-align: center;
            padding: 2rem 0 0.8rem 0;
        }

        .footer-links {
            color: #ffffff;
            font-weight: 800;
            margin-top: 0.35rem;
        }

        @media (max-width: 760px) {
            .metric-strip {
                grid-template-columns: 1fr;
            }

            .hero {
                padding-top: 1.7rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Load movie data from CSV
# ------------------------------------------------------------
@st.cache_data
def load_movies():
    """Load the movie dataset from movies.csv."""
    return pd.read_csv("movies.csv")


movies_df = load_movies()


# ------------------------------------------------------------
# Sidebar information
# ------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🎬 Movie AI")
    st.markdown(
        """
        <div class="sidebar-box">
            <strong>📌 About Project</strong><br>
            Netflix-style AI Movie Recommendation System that recommends movies based
            on genre, language, and mood using Python, Pandas, and Streamlit. Built
            with a clean rule-based filtering approach for fast and explainable
            recommendations.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="sidebar-box">
            <strong>🛠 Technologies Used</strong><br>
            Python<br>
            Streamlit<br>
            Pandas
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="sidebar-box">
            <strong>🍿 Total Movies</strong><br>
            {len(movies_df)} movies available
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="sidebar-box">
            <strong>👩‍💻 Developer Name</strong><br>
            Simran
        </div>
        """,
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------
# Homepage hero section
# ------------------------------------------------------------
st.markdown(
    """
    <section class="hero">
        <div class="hero-badge">🎬 Netflix-Inspired Recommendation App</div>
        <h1 class="hero-title">AI Movie <span>Recommendation</span> System</h1>
        <p class="subtitle">Find your next perfect watch by genre, language and mood.</p>
        <p class="intro">
            Welcome to a modern, beginner-friendly movie recommendation system built
            for an AI internship project. This app uses clean rule-based filtering
            with Pandas instead of machine learning, making the recommendation logic
            simple, transparent and easy to explain.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.divider()


# ------------------------------------------------------------
# Quick project metrics
# ------------------------------------------------------------
st.markdown(
    f"""
    <div class="metric-strip">
        <div class="metric-card"><strong>{len(movies_df)}</strong>🎞 Movies</div>
        <div class="metric-card"><strong>{movies_df["Genre"].nunique()}</strong>🎭 Genres</div>
        <div class="metric-card"><strong>{movies_df["Language"].nunique()}</strong>🌍 Languages</div>
        <div class="metric-card"><strong>{movies_df["Mood"].nunique()}</strong>😊 Mood Categories</div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Search bar for direct movie lookup
# ------------------------------------------------------------
st.markdown('<div class="section-title">🔎 Search Movie</div>', unsafe_allow_html=True)
search_query = st.text_input(
    "Search movie...",
    placeholder="Search movie...",
    label_visibility="collapsed",
)

if search_query:
    searched_movies = movies_df[
        movies_df["Movie"].str.contains(search_query, case=False, na=False)
    ].sort_values(by=["Rating", "Year"], ascending=[False, False])

    st.markdown(
        f"🍿 **{len(searched_movies)} movie(s) found for:** `{search_query}`"
    )

    if searched_movies.empty:
        st.warning("⚠️ No matching movie found. Try another title.")
    else:
        search_columns = st.columns(3)
        for index, movie in searched_movies.head(6).reset_index(drop=True).iterrows():
            with search_columns[index % 3]:
                st.markdown(
                    f"""
                    <div class="movie-card">
                        <div class="poster">
                            <div>
                                <span>🎬 {movie["Movie"]}</span>
                                <small>{movie["Genre"]} • {movie["Year"]}</small>
                            </div>
                        </div>
                        <h3>🎬 {movie["Movie"]}</h3>
                        <div class="movie-meta">
                            ⭐ <strong>IMDb Rating:</strong> {movie["Rating"]}<br>
                            🎭 <strong>Genre:</strong> {movie["Genre"]}<br>
                            🌍 <strong>Language:</strong> {movie["Language"]}<br>
                            😊 <strong>Mood:</strong> {movie["Mood"]}<br>
                            📅 <strong>Year:</strong> {movie["Year"]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# ------------------------------------------------------------
# User preference inputs
# ------------------------------------------------------------
st.markdown('<div class="section-title">🎯 Choose Your Preferences</div>', unsafe_allow_html=True)

input_col_1, input_col_2, input_col_3 = st.columns(3)

with input_col_1:
    selected_genre = st.selectbox("🎭 Genre", sorted(movies_df["Genre"].unique()))

with input_col_2:
    selected_language = st.selectbox("🌍 Language", sorted(movies_df["Language"].unique()))

with input_col_3:
    selected_mood = st.selectbox("😊 Mood", sorted(movies_df["Mood"].unique()))


# ------------------------------------------------------------
# Recommendation logic using Pandas filtering
# ------------------------------------------------------------
if st.button("🎯 Recommend Movies"):
    with st.spinner("Finding perfect movies for you..."):
        time.sleep(1)
        recommendations = movies_df[
            (movies_df["Genre"] == selected_genre)
            & (movies_df["Language"] == selected_language)
            & (movies_df["Mood"] == selected_mood)
        ].sort_values(by=["Rating", "Year"], ascending=[False, False])

    st.markdown(
        f'<div class="section-title">🍿 Total Recommendations Found: {len(recommendations)}</div>',
        unsafe_allow_html=True,
    )

    if recommendations.empty:
        st.warning(
            "⚠️ No movie found for this exact combination. Please try another genre, language or mood."
        )
    else:
        card_columns = st.columns(3)

        for index, movie in recommendations.reset_index(drop=True).iterrows():
            with card_columns[index % 3]:
                st.markdown(
                    f"""
                    <div class="movie-card">
                        <div class="poster">
                            <div>
                                <span>🎬 {movie["Movie"]}</span>
                                <small>{movie["Genre"]} • {movie["Year"]}</small>
                            </div>
                        </div>
                        <h3>🎬 {movie["Movie"]}</h3>
                        <div class="movie-meta">
                            ⭐ <strong>IMDb Rating:</strong> {movie["Rating"]}<br>
                            🎭 <strong>Genre:</strong> {movie["Genre"]}<br>
                            🌍 <strong>Language:</strong> {movie["Language"]}<br>
                            😊 <strong>Mood:</strong> {movie["Mood"]}<br>
                            📅 <strong>Year:</strong> {movie["Year"]}<br>
                            ⏱ <strong>Duration:</strong> {movie["Duration"]}
                        </div>
                        <div class="movie-desc">
                            📝 {movie["Description"]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
else:
    st.info("👆 Select your preferences and click the red button to get movie recommendations.")


# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------
st.divider()
st.markdown(
    """
    <div class="footer">
        Developed by Simran<br>
        Python • Pandas • Streamlit
        <div class="footer-links">GitHub | LinkedIn</div>
    </div>
    """,
    unsafe_allow_html=True,
)
