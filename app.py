import streamlit as st
import pandas as pd
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Streamlit Feature Demo",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Load hero image
try:
    hero_image = "hero_image.png"
except:
    hero_image = None

# Sidebar Navigation
with st.sidebar:
    st.image(hero_image, use_column_width=True)
    st.title("Streamlit Demo")
    st.info("Navigate through the app to explore different Streamlit features.")
    
    choice = st.radio("Go to", [
        "Introduction", 
        "Basic Elements", 
        "Widgets", 
        "Data Display", 
        "Charts", 
        "Media", 
        "Layouts",
        "Interactive Forms"
    ])

# Helper function to show code
def show_code(code_str):
    st.code(code_str, language='python')

# --- SECTION: Introduction ---
if choice == "Introduction":
    st.title("Welcome to Streamlit! 🚀")
    if hero_image:
        st.image(hero_image, use_column_width=True)
    
    st.markdown("""
    Streamlit is an open-source Python library that makes it easy to create and share beautiful, custom web apps for machine learning and data science.
    In just a few minutes you can build and deploy powerful data apps.
    
    ### Key Features:
    - **Simple API**: Designed to be intuitive.
    - **No HTML/CSS/JS required**: Build everything in Python.
    - **Fast Development Cycle**: Instant updates as you edit code.
    """)
    
    st.warning("👈 Use the sidebar to navigate through various examples!")

# --- SECTION: Basic Elements ---
elif choice == "Basic Elements":
    st.title("Basic Elements")
    st.markdown("Streamlit supports various ways to display text and basic content.")
    
    st.subheader("1. Text Display")
    st.write("`st.write()` is the swiss-army knife of Streamlit commands.")
    st.write("It can handle text, charts, dataframes, and more.")
    show_code('st.write("Hello World")')
    
    st.subheader("2. Markdown")
    st.markdown("You can use **Markdown** syntax efficiently.")
    show_code('st.markdown("You can use **Markdown** syntax efficiently.")')
    
    st.subheader("3. Headers & Subheaders")
    st.header("This is a Header")
    st.subheader("This is a Subheader")
    
    st.subheader("4. LaTeX")
    st.latex(r''' e^{i\pi} + 1 = 0 ''')
    show_code("st.latex(r''' e^{i\pi} + 1 = 0 ''')")
    
    st.subheader("5. Code Blocks")
    st.code("""def hello():
    print("Hello, Streamlit!")""", language="python")

# --- SECTION: Widgets ---
elif choice == "Widgets":
    st.title("Interactive Widgets")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Buttons & Checkboxes")
        if st.button("Click Me"):
            st.success("Button clicked!")
        
        if st.checkbox("Show details"):
            st.info("Here are the details you asked for.")
            
        st.subheader("Selection")
        option = st.selectbox(
            'What is your favorite color?',
            ('Red', 'Green', 'Blue'))
        st.write('You selected:', option)
        
        options = st.multiselect(
            'What are your favorite colors?',
            ['Green', 'Yellow', 'Red', 'Blue'],
            ['Yellow', 'Red'])
        st.write('You selected:', options)

    with col2:
        st.subheader("Numeric Inputs")
        number = st.number_input('Insert a number')
        st.write('The current number is ', number)
        
        slider_val = st.slider("Select a range", 0, 100, (25, 75))
        st.write("Range selected:", slider_val)
        
        st.subheader("Text Inputs")
        title = st.text_input('Movie title', 'Life of Brian')
        st.write('The current movie title is', title)
        
        txt = st.text_area('Text to analyze', '''
        It was the best of times, it was the worst of times...
        ''')

# --- SECTION: Data Display ---
elif choice == "Data Display":
    st.title("Data Display")
    
    df = pd.DataFrame(
        np.random.randn(50, 20),
        columns=('col %d' % i for i in range(20)))

    st.subheader("1. Dataframe (Interactive)")
    st.dataframe(df.head(10))
    show_code("st.dataframe(df.head(10))")
    
    st.subheader("2. Table (Static)")
    st.table(df.head(5))
    
    st.subheader("3. Metrics")
    col1, col2, col3 = st.columns(3)
    col1.metric("Temperature", "70 °F", "1.2 °F")
    col2.metric("Wind", "9 mph", "-8%")
    col3.metric("Humidity", "86%", "4%")
    
    st.subheader("4. JSON")
    st.json({
        'foo': 'bar',
        'baz': 'boz',
        'stuff': [
            'stuff 1',
            'stuff 2',
            'stuff 3',
        ]
    })

# --- SECTION: Charts ---
elif choice == "Charts":
    st.title("Charts & Plotting")
    
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['a', 'b', 'c'])

    st.subheader("Line Chart")
    st.line_chart(chart_data)
    show_code("st.line_chart(chart_data)")
    
    st.subheader("Area Chart")
    st.area_chart(chart_data)
    
    st.subheader("Bar Chart")
    st.bar_chart(chart_data)
    
    st.subheader("Map")
    map_data = pd.DataFrame(
        np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
        columns=['lat', 'lon'])
    st.map(map_data)

# --- SECTION: Media ---
elif choice == "Media":
    st.title("Media Elements")
    
    st.subheader("Images")
    if hero_image:
        st.image(hero_image, caption="AI Generated Hero Image", use_column_width=True)
    
    st.subheader("Audio (Example)")
    # st.audio("path/to/audio.mp3")
    st.info("Audio player placeholder (requires actual file)")
    
    st.subheader("Video (Example)")
    # st.video("path/to/video.mp4")
    st.info("Video player placeholder (requires actual file)")
    st.write("You can also embed YouTube videos:")
    st.video("https://www.youtube.com/watch?v=B2iAodr0fOo")

# --- SECTION: Layouts ---
elif choice == "Layouts":
    st.title("Layouts & Containers")
    
    st.subheader("Columns")
    col1, col2 = st.columns(2)
    col1.write("Column 1")
    col1.button("Btn 1")
    col2.write("Column 2")
    col2.button("Btn 2")
    
    st.subheader("Tabs")
    tab1, tab2, tab3 = st.tabs(["Cat", "Dog", "Owl"])
    
    with tab1:
        st.header("A cat")
        st.write("Meow")
    with tab2:
        st.header("A dog")
        st.write("Woof")
    with tab3:
        st.header("An owl")
        st.write("Hoot")
        
    st.subheader("Expander")
    with st.expander("See explanation"):
        st.write("""
            The chart above shows some numbers I picked for you.
            I rolled actual dice for these, so they're *guaranteed* to
            be random.
        """)
        
    st.subheader("Container")
    with st.container():
        st.write("This is inside a container")
        st.bar_chart(np.random.randn(50, 3))

# --- SECTION: Interactive Forms ---
elif choice == "Interactive Forms":
    st.title("Interactive Forms")
    
    min_value = 0
    max_value = 100
    
    with st.form("my_form"):
        st.write("Inside the form")
        slider_val = st.slider("Form slider", min_value, max_value)
        checkbox_val = st.checkbox("Form checkbox")
        
        # Every form must have a submit button.
        submitted = st.form_submit_button("Submit")
        
    if submitted:
        st.write("slider", slider_val, "checkbox", checkbox_val)
    else:
        st.write("Press submit")
