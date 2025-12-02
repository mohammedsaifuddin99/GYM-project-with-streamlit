import streamlit as st
import requests
from  datetime import date

# --------------------- ADD MEMBERS --------------------- #
@st.dialog('add members')
def add_members_dialog():
    name = st.text_input("Enter name ")
    age = st.number_input("Enter ur age", min_value=1, max_value=100)
    gender = st.selectbox("Select gender", ['Male', 'female'])
    contact = st.text_input("Enter ur number ")
    membership_type = st.selectbox("Select ur membership ",['Monthly','yearly','Half yearly','Quartly'] )
    start_date = st.date_input(
    "select start date",
    value=date(2025, 11, 24),
    min_value=date(2025, 11, 24),
    max_value=date(2028, 11, 10)
)
    end_date = st.date_input(
    "select end date",
    value=date(2025, 11, 24),
    min_value=date(2025, 11, 24),
    max_value=date(2028, 11, 10)
)
    add_btn = st.button("confirm ", type='primary')
    if add_btn:
        url = f"http://127.0.0.1:8000/addmembers?name={name}&age={age}&gender={gender}&contact={contact}&membership_type={membership_type}&start_date={start_date}&end_date={end_date}"
        res = requests.post(url)
        if res.status_code == 200:
            st.success("Member added successfully")


# --------------------- UPDATE MEMBERS --------------------- #
@st.dialog('update members')
def update_members_dialog():
    if st.session_state.get("update_result") is None:
        st.session_state.update_result = None

    name = st.text_input("Enter name")
    age = st.number_input("Enter age", min_value=1, max_value=100)
    gender = st.selectbox("Select gender", ["Male", "Female"])
    member_id = st.number_input("Enter member ID", min_value=1)

    if st.button("Confirm", type='primary'):
        url = f"http://127.0.0.1:8000/updatemembers?name={name}&age={age}&gender={gender}&member_id={member_id}"
        res = requests.put(url)

        if res.status_code == 200:
            st.session_state.update_result = "Member updated successfully"

    if st.session_state.update_result:
        st.success(st.session_state.update_result)



# --------------------- SINGLE MEMBER --------------------- #
@st.dialog('search single member')
def single_members_dialog():
    # safe initialization
    if st.session_state.get("single_data") is None:
        st.session_state.single_data = None

    member_id = st.number_input("Enter member ID", min_value=1)

    if st.button("Confirm", type='primary'):
        url = f"http://127.0.0.1:8000/singlemembers?member_id={member_id}"
        res = requests.get(url)

        if res.status_code == 200:
            st.session_state.single_data = res.json()

    if st.session_state.single_data:
        st.success("Member fetched successfully")
        st.write("### Member Details")
        st.json(st.session_state.single_data)


# --------------------- DELETE MEMBER --------------------- #
@st.dialog('delete member')
def delete_members_dialog():
    delete_member = st.number_input("enter member id " , min_value=1)
    add_btn = st.button("confirm ", type='primary')
    if add_btn:
        url = f"http://127.0.0.1:8000/deletemembers?member_id={delete_member}"
        res = requests.delete(url)
        if res.status_code == 200:
            st.error("member deleted successfully")

# --------------------- MAIN UI --------------------- # 
st.header("My Fitness GYM ")
with st.sidebar:
    tab1 , tab2 , tab3 = st.tabs(['Members', 'Attendes', 'Payments'])

# --------------------- MEMBERS TAB --------------------- #
with tab1:
    if st.button('Add member', type='primary'):
      add_members_dialog()
    
    if st.button('Update member', type='primary'):
        update_members_dialog()

    if st.button('see single  member', type='primary'):
        single_members_dialog()

    if st.button('delete member', type='primary'):
        delete_members_dialog()

    if st.button ("See all members ", type='primary'):
        res = requests.get("http://127.0.0.1:8000/members")
        if res.status_code == 200:
            res = res.json()
            for members in res:
                with st.container(border=True):
                    st.subheader(members[1])
                    st.write(members[2] + " | " + members[3] + " | " + members[4])
 


#------ attendance -----------#

@st.dialog('search single member attendance')
def single_attendance_dialog():
    # safe initialization
    if st.session_state.get("single_data") is None:
        st.session_state.single_data = None

    member_id = st.number_input("Enter member ID", min_value=1)

    if st.button("Confirm", type='primary'):
        url = f"http://127.0.0.1:8000/attendance?member_id={member_id}"
        res = requests.get(url)

        if res.status_code == 200:
            st.session_state.single_data = res.json()

    if st.session_state.single_data:
        st.success("Member attendance fetched successfully")
        st.write("### Member Details")
        st.json(st.session_state.single_data)

    #-------------------see all attendance -----------------------#

@st.dialog('See all members  attendance')
def all_attendance_dialog():
    if st.button("Confirm", type='primary'):
        res = requests.get("http://127.0.0.1:8000/all_attendance")
        if res.status_code == 200:
            res = res.json()
    if res :
        st.json(res)






 
with tab2:
     
    if st.button('search single member attendance', type='primary'):
        single_attendance_dialog()

    if st.button('See all members  attendance', type='primary'):
        all_attendance_dialog()






#------ payments -----------#

@st.dialog('search single member payments')
def single_payment_dialog():
    # safe initialization
    if st.session_state.get("single_data") is None:
        st.session_state.single_data = None

    member_id = st.number_input("Enter member ID", min_value=1)

    if st.button("Confirm", type='primary'):
        url = f"http://127.0.0.1:8000/payment_per_person?member_id={member_id}"
        res = requests.get(url)

        if res.status_code == 200:
            st.session_state.single_data = res.json()

    if st.session_state.single_data:
        st.success("Member payment fetched successfully")
        st.write("### Member Details")
        st.json(st.session_state.single_data)






with tab3:
#    st.write("Payments Section")
    if st.button('search single member payments', type='primary'):
       single_payment_dialog():


    if st.button ("See all payments ", type='primary'):
        res = requests.get("http://127.0.0.1:8000/payments")
        if res.status_code == 200:
            res = res.json()
            for members in res:
                with st.container(border=True):
                    st.subheader(members[1])
                    st.write(members[2] + " | " + members[3] + " | " + members[4] + "|" + members[5])

