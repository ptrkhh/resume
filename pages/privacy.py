import streamlit as st

st.title("Privacy policy")
st.markdown("""
*rclone OAuth client · last updated 7 December 2026*

"rclone" is a Google OAuth client registered by Patrick Hermawan for personal use of the
open-source tool [rclone](https://rclone.org) with Patrick's own Google accounts. It is not offered to anyone else.

- **What it accesses:** files in the Google Drive of the signed-in account, only while rclone runs.
- **Where the data goes:** directly between Google and the computer running rclone. The app has no server
  of its own, and the developer collects nothing.
- **Sharing:** Google user data is not sold or shared with anyone.
- **Storage and deletion:** the sign-in token stays in rclone's config file on that computer.
  Remove access at any time at [myaccount.google.com/permissions](https://myaccount.google.com/permissions).

Use of information received from Google APIs adheres to the
[Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy),
including the Limited Use requirements.

Contact: see [contactpatrick.streamlit.app](https://contactpatrick.streamlit.app).
""")
