import streamlit as st

st.set_page_config(page_title="AI TRAVEL FINDER", page_icon="🌍", layout="wide")

st.title("🌍 AI TRAVEL FINDER")
st.write("Tell me your mood : **adventure,peace,beach,hills,historical,romantic,spiritual,wildlife,desert,waterfall**")

# https://loremflickr.com/
# https://loremflickr.com/WIDTH/HEIGHT/KEYWORD1,KEYWORD2
# FREE , OPEN SOURCE , NO API KEY , IMG , ST.IMAGE

places = {
    "adventure": {
        "place": "Ladakh",
        "desc": "🏔️ Perfect for travelling , riding and beautiful lakes",
        "images": [
            "https://loremflickr.com/500/300/ladakh,travel",
            "https://loremflickr.com/500/300/ladakh,lakes"
        ],
        "video_search": "Ladakh travel guide 2025"
    },

    "peace": {
        "place": "Rishikesh",
        "desc": "🧘 Calm place for yoga , meditation and riverside",
        "images": [
            "https://loremflickr.com/500/300/Rishikesh,ganga",
            "https://loremflickr.com/500/300/laxman,jhula,rishikesh"
        ],
        "video_search": "Rishikesh travel guide 2025"
    },

    "beach": {
        "place": "Goa",
        "desc": "🏖️ Enjoy Beaches,nightlife , water sports and seafood",
        "images": [
            "https://loremflickr.com/500/300/goa_beach,india",
            "https://loremflickr.com/500/300/casino,goa"
        ],
        "video_search": "Goa travel guide 2025"
    },

    "hills": {
        "place": "Manali",
        "desc": "🏔️ Best For Trekking, snow",
        "images": [
            "https://loremflickr.com/500/300/manali,hills",
            "https://loremflickr.com/500/300/lake,manali"
        ],
        "video_search": "Manali Travel guide 2025"
    },

    "historical": {
        "place": "Jaipur",
        "desc": "🏰 Forts,palaces and royal pink city",
        "images": [
            "https://loremflickr.com/500/300/jaipur,fort",
            "https://loremflickr.com/500/300/amber,fort,jaipur"
        ],
        "video_search": "Jaipur travel guide 2025"
    },
    "romantic": {
        "place": "Udaipur",
        "desc": "💑 City of Lakes — boat rides, sunset palaces and romantic ambiance",
        "images": [
            "https://loremflickr.com/500/300/udaipur,lake",
            "https://loremflickr.com/500/300/udaipur,palace"
        ],
        "video_search": "Udaipur travel guide 2025"
    },

    "spiritual": {
        "place": "Varanasi",
        "desc": "🪔 Ancient ghats, evening aarti and the holy Ganges",
        "images": [
            "https://loremflickr.com/500/300/varanasi,ghat",
            "https://loremflickr.com/500/300/varanasi,aarti"
        ],
        "video_search": "Varanasi travel guide 2025"
    },

    "wildlife": {
        "place": "Jim Corbett",
        "desc": "🐯 Thrilling safaris, tigers and dense jungle experience",
        "images": [
            "https://loremflickr.com/500/300/jim,corbett,tiger",
            "https://loremflickr.com/500/300/jungle,safari,india"
        ],
        "video_search": "Jim Corbett safari guide 2025"
    },

    "desert": {
        "place": "Rann of Kutch",
        "desc": "🐪 Golden sand dunes, camel rides, desert camps and the vast white salt desert of Kutch",
        "images": [
            "https://loremflickr.com/500/300/kutch,desert",
            "https://loremflickr.com/500/300/kutch,rann,white,desert"
        ],
        "video_search": "Rann of Kutch travel guide 2025"
    },

    "waterfall": {
        "place": "Karnataka",
        "desc": "🌊 Lush forests, misty waterfalls and coffee plantations",
        "images": [
            "https://loremflickr.com/500/300/Karnataka,JogFalls",
            "https://loremflickr.com/500/300/Karnataka,waterfall"
        ],
        "video_search": "Coorg travel guide 2025"
    }
}

# query
query = st.chat_input("Where do you want to go? (e.g. I want adventure)")

if query:
    q = query.lower()

    for mood in places:
        if mood in q:
            data = places[mood]

            st.subheader(f"📍 Recommended Place : {data['place']}")
            st.info(data["desc"])

            # photos
            cols = st.columns(2)
            for i, img_url in enumerate(data["images"]):
                cols[i].image(img_url, use_container_width=True)

            # video
            st.subheader("🎥 Travel Video")
            yt_url = f"https://www.youtube.com/results?search_query={data['video_search'].replace(' ', '+')}"
            st.link_button("▶️ Watch From here", yt_url)

            # map
            st.subheader("📍 Location")
            st.components.v1.iframe(
                f"https://maps.google.com/maps?q={data['place']}&t=&z=12&ie=UTF8&iwloc=&output=embed",
                height=500
            )

            break
    else:
        st.warning("😅 Try Typing : **adventure,hills,beach,peace,historical**")