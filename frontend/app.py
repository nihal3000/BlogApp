import streamlit as st
import requests
from datetime import datetime
import os

# --- API Configuration ---
# Use an environment variable for the API URL, with a local fallback
API_BASE_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

def get_posts():
    try:

        response = requests.get(f"{API_BASE_URL}/posts/")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        st.error(f"Error fetching posts: {e}")
        return []
    
def create_post(title, content):
    try:
        response = requests.post(f"{API_BASE_URL}/posts/", json={"title": title, "content": content})
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        st.error(f"Error creating post: {e}")
        return None
    
def update_post(post_id, title, content):
    try:
        response = requests.put(f"{API_BASE_URL}/posts/{post_id}", json={"title": title, "content": content})
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        st.error(f"Error updating post: {e}")
        return None

def delete_post(post_id):
    try:
        response = requests.delete(f"{API_BASE_URL}/posts/{post_id}")
        response.raise_for_status()
        return True
    except requests.RequestException as e:
        st.error(f"Error deleting post: {e}")
        return False
    
def view_all_posts():
    st.subheader("Latest Blog Posts from Hyderabad")
    posts = get_posts()
    if posts:
        for post in posts:
            ts = datetime.fromisoformat(post['created_at'])
            st.markdown(f"### {post['title']}")
            st.caption(f"Posted on {ts.strftime('%B %d, %Y at %I:%M %p')}")
            st.markdown(f"> {post['content']}")
            st.markdown("---")
    else:
        st.info("No posts found. Why not create one?")
    
def create_new_post():
    st.subheader("Create a New Post")
    with st.form("new_post_form", clear_on_submit=True):
        title = st.text_input("Title")
        content = st.text_area("Content")
        submitted = st.form_submit_button("Create Post")
        if submitted:
            if title and content:
                if create_post(title, content):
                    st.rerun() # Refresh page on success
            else:
                st.warning("Please fill in both title and content.")

def manage_posts():
    st.subheader("Edit or Delete a Post")
    posts = get_posts()
    if not posts:
        st.info("No posts to manage.")
        return

    post_titles = {f"{post['id']}: {post['title']}": post for post in posts}
    selected_title = st.selectbox("Select a post", post_titles.keys())
    
    if selected_title:
        selected_post = post_titles[selected_title]
        
        # --- Edit Form ---
        st.markdown("#### Edit Post")
        with st.form(f"edit_{selected_post['id']}"):
            new_title = st.text_input("Title", value=selected_post['title'])
            new_content = st.text_area("Content", value=selected_post['content'])
            submitted = st.form_submit_button("Update Post")
            if submitted:
                if update_post(selected_post['id'], new_title, new_content):
                    st.rerun()

        # --- Delete Section ---
        st.markdown("#### Delete Post")
        with st.expander("Click here to delete this post"):
            st.warning("This action is permanent and cannot be undone.")
            if st.button("DELETE THIS POST PERMANENTLY", key=f"delete_{selected_post['id']}"):
                if delete_post(selected_post['id']):
                    st.rerun()

# --- Main App ---
st.set_page_config(page_title="Modern Blog", layout="wide")
st.title("✒️ The Modern Blog App")
st.markdown("Greetings from Hyderabad! Welcome to your personal blog, powered by FastAPI and Streamlit.")

PAGES = {
    "View All Posts": view_all_posts,
    "Create New Post": create_new_post,
    "Manage Posts": manage_posts,
}

st.sidebar.title("Navigation")
selection = st.sidebar.radio("Go to", list(PAGES.keys()))
page = PAGES[selection]
page()