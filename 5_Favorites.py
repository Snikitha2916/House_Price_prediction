
import streamlit as st

st.set_page_config(
    page_title="Favourites | HomePrice",
    page_icon="❤️",
    layout="wide"
)

# Page heading
st.title("❤️ My Favourite Properties")
st.write("All your saved properties in one place.")
st.divider()

# Initialize favourites
if "favorites" not in st.session_state:
    st.session_state.favorites = []

favorites = st.session_state.favorites

# Summary
col1, col2 = st.columns(2)

col1.metric("Saved Properties", len(favorites))
col2.metric(
    "Total Estimated Value",
    f"₹{sum(p['price'] for p in favorites):.2f} Lakhs"
)

st.divider()

# Display favourites
if favorites:

    st.markdown("## Your Saved Homes")

    for index, property in enumerate(favorites):

        with st.container(border=True):

            col1, col2 = st.columns([1, 2])

            with col1:
                st.image(
                    property.get(
                        "image",
                        "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=700"
                    ),
                    use_container_width=True
                )

            with col2:
                st.subheader(property["name"])

                st.write("📍", property["location"])
                st.write(
                    f"🏠 {property['type']} | "
                    f"🛏️ {property['bedrooms']} Bedrooms"
                )

                st.write(
                    f"📐 {property['area']} sq.ft | "
                    f"🚿 {property['bathrooms']} Bathrooms"
                )

                st.markdown(
                    f"### ₹{property['price']:.2f} Lakhs"
                )

                if st.button(
                    "Remove from Favourites",
                    key=f"remove_{index}"
                ):
                    st.session_state.favorites.pop(index)
                    st.rerun()

    st.divider()

    if st.button("🗑️ Clear All Favourites"):
        st.session_state.favorites = []
        st.rerun()

else:

    st.info("You haven't saved any properties yet.")

    st.markdown("""
    ### Start exploring your dream home!

    Visit Explore Properties and click the
    ❤️ Add to Favourites button to save properties.
    """)

    if st.button("Explore Properties", use_container_width=True):
        st.switch_page("pages/1_Explore.py")

st.divider()

st.caption(
    "HomePrice | Your favourite homes, all in one place."
)
