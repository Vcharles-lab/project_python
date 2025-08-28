import pandas as pd
import streamlit as st


def load_data():
    df = pd.read_csv("aircrahesFullDataUpdated_2024.csv")
    df["Country/Region"]  = df["Country/Region"].fillna("None")
    df["Operator"] = df["Operator"].fillna("None")
    df["Decade"] = (df["Year"] // 10) * 10
    df["Country/Region"] = df["Country/Region"].replace("California","United State")
    df["Country/Region"] = df["Country/Region"].replace(" Alaska","United State")
    df["Country/Region"] = df["Country/Region"].replace("'-","zambia")
    df["Country/Region"] = df["Country/Region"].replace("Alaska","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("10","Afghanistan")
    df["Country/Region"] = df["Country/Region"].replace("Colorado","China")
    df["Country/Region"] = df["Country/Region"].replace("Canary","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Chechnya","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Channel","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Belgian","Brazil")
    df["Country/Region"] = df["Country/Region"].replace("Bali","Bolivia")
    df["Country/Region"] = df["Country/Region"].replace("Black","Botswana")
    df["Country/Region"] = df["Country/Region"].replace("Aichi","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Calabria","colombia")
    df["Country/Region"] = df["Country/Region"].replace("British","Bolivia")
    df["Country/Region"] = df["Country/Region"].replace("Cameroons","Canada")
    df["Country/Region"] = df["Country/Region"].replace("China?","China")
    df["Country/Region"] = df["Country/Region"].replace("Democratic","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("East","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Equatorial","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Florida","France")
    df["Country/Region"] = df["Country/Region"].replace("Florida?","France")
    df["Country/Region"] = df["Country/Region"].replace("French","China")
    df["Country/Region"] = df["Country/Region"].replace("Greece","Germany")
    df["Country/Region"] = df["Country/Region"].replace("Greenland","Ghana")
    df["Country/Region"] = df["Country/Region"].replace("Guangxi","Germany")
    df["Country/Region"] = df["Country/Region"].replace("Hawaii","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Idaho","India")
    df["Country/Region"] = df["Country/Region"].replace("Iowa","India")
    df["Country/Region"] = df["Country/Region"].replace("Isle","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Kansas","Kyrgyzstan")
    df["Country/Region"] = df["Country/Region"].replace("Loas","Lebanon")
    df["Country/Region"] = df["Country/Region"].replace("Michigan","Malta")
    df["Country/Region"] = df["Country/Region"].replace("near","Nigeria")
    df["Country/Region"] = df["Country/Region"].replace("new","Niger")
    df["Country/Region"] = df["Country/Region"].replace("Neveda","United State")
    df["Country/Region"] = df["Country/Region"].replace("Newfoundland","Norway")
    df["Country/Region"] = df["Country/Region"].replace("North","Norway")
    df["Country/Region"] = df["Country/Region"].replace("Northern","Norway")
    df["Country/Region"] = df["Country/Region"].replace("Ohio","Oman")
    df["Country/Region"] = df["Country/Region"].replace("Oklahoma","Oman")
    df["Country/Region"] = df["Country/Region"].replace("ON","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Puerto","Pakistan")
    df["Country/Region"] = df["Country/Region"].replace("Sarawak","Somalia")
    df["Country/Region"] = df["Country/Region"].replace("SK","Syria")
    df["Country/Region"] = df["Country/Region"].replace("Tennesee","Tennessee")
    df["Country/Region"] = df["Country/Region"].replace("Utah","United State")
    df["Country/Region"] = df["Country/Region"].replace("Virginia","Venezuela")
    df["Country/Region"] = df["Country/Region"].replace("West","United State")
    df["Country/Region"] = df["Country/Region"].replace("Wyoming","United State")
    df["Country/Region"] = df["Country/Region"].replace("Alabama","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Alaksa","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Arizona","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Arkansas","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Austria","Australia")
    df["Country/Region"] = df["Country/Region"].replace("BC","Brazil")
    df["Country/Region"] = df["Country/Region"].replace("Connecticut","California")
    df["Country/Region"] = df["Country/Region"].replace("Illinois","India")
    df["Country/Region"] = df["Country/Region"].replace("Kentucky","Kazakhstan")
    df["Country/Region"] = df["Country/Region"].replace("Louisiana","Lebanon")
    df["Country/Region"] = df["Country/Region"].replace("Maine","Malta")
    df["Country/Region"] = df["Country/Region"].replace("Manitoba","Moldova")
    df["Country/Region"] = df["Country/Region"].replace("Martinique","Moldova")
    df["Country/Region"] = df["Country/Region"].replace("Maryland","Malta")
    df["Country/Region"] = df["Country/Region"].replace("Massachusetts","Malta")
    df["Country/Region"] = df["Country/Region"].replace("Indiana","India")
    df["Country/Region"] = df["Country/Region"].replace("Minnesota","Moldova")
    df["Country/Region"] = df["Country/Region"].replace("Mississippi","Moldova")
    df["Country/Region"] = df["Country/Region"].replace("Missouri","Malta")
    df["Country/Region"] = df["Country/Region"].replace("Montana","Moldova")
    df["Country/Region"] = df["Country/Region"].replace("Nebraska","Norway")
    df["Country/Region"] = df["Country/Region"].replace("Nunavut","Nigeria")
    df["Country/Region"] = df["Country/Region"].replace("Oregon","Oman")
    df["Country/Region"] = df["Country/Region"].replace("Pennsylvania","Pakistan")
    df["Country/Region"] = df["Country/Region"].replace("Quebec","Angola")
    df["Country/Region"] = df["Country/Region"].replace("Wisconsin","United State")
    df["Country/Region"] = df["Country/Region"].replace("Algarve","Algeria")
    df["Country/Region"] = df["Country/Region"].replace("Atlantic","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Ayrshire","Angola")
    df["Country/Region"] = df["Country/Region"].replace("Beni","Bolivia")
    df["Country/Region"] = df["Country/Region"].replace("honoduras","honduras")
    df["Country/Region"] = df["Country/Region"].replace("Swallow\r\nSwallow?","Syria")
    df["Country/Region"] = df["Country/Region"].replace("Norway\tCHC","Norway")
    df["Country/Region"] = df["Country/Region"].replace("100","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("India\tPawan","India")
    df["Country/Region"] = df["Country/Region"].replace("NYSU","Norway")
    df["Country/Region"] = df["Country/Region"].replace("NWT Canada","Canada")
    df["Country/Region"] = df["Country/Region"].replace("brazil\tLoide","Brazil")
    df["Country/Region"] = df["Country/Region"].replace("Cook","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Vera","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Spain\r\n\t\r\nMoron","Spain")
    df["Country/Region"] = df["Country/Region"].replace("Miles","Morocco")
    df["Country/Region"] = df["Country/Region"].replace("USSRAeroflot","United State")
    df["Country/Region"] = df["Country/Region"].replace("Beni","Benin")
    df["Country/Region"] = df["Country/Region"].replace("PQ","Pakistan")
    df["Country/Region"] = df["Country/Region"].replace("San","Spain")
    df["Country/Region"] = df["Country/Region"].replace("Bias","Brazil")
    df["Country/Region"] = df["Country/Region"].replace("Virgin","Venezuela")
    df["Country/Region"] = df["Country/Region"].replace("off","Oman")
    df["Country/Region"] = df["Country/Region"].replace("Jiangsu","China")
    df["Country/Region"] = df["Country/Region"].replace("Kodiak","United State")
    df["Country/Region"] = df["Country/Region"].replace("Labrador","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Mariana","United State")
    df["Country/Region"] = df["Country/Region"].replace("Northwest","Netherlands")
    df["Country/Region"] = df["Country/Region"].replace("Okinawa","Japan")
    df["Country/Region"] = df["Country/Region"].replace("Ontario","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Sicily","Italy")
    df["Country/Region"] = df["Country/Region"].replace("South","Suriname")
    df["Country/Region"] = df["Country/Region"].replace("Surrey","England")
    df["Country/Region"] = df["Country/Region"].replace("Valle","Venezuela")
    df["Country/Region"] = df["Country/Region"].replace("WA","United State")
    df["Country/Region"] = df["Country/Region"].replace("WYSU","United State")
    df["Country/Region"] = df["Country/Region"].replace("Alberta","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Brisbane","Australia")
    df["Country/Region"] = df["Country/Region"].replace("Buea","Cameroon")
    df["Country/Region"] = df["Country/Region"].replace("California?","California")
    df["Country/Region"] = df["Country/Region"].replace("Californiia","California")
    df["Country/Region"] = df["Country/Region"].replace("Crete","Greece")
    df["Country/Region"] = df["Country/Region"].replace("Delaware","United State")
    df["Country/Region"] = df["Country/Region"].replace("EL","Ecuador")
    df["Country/Region"] = df["Country/Region"].replace("Hati","Haiti")
    df["Country/Region"] = df["Country/Region"].replace("Hong","China")
    df["Country/Region"] = df["Country/Region"].replace("HIPan","Hungary")
    df["Country/Region"] = df["Country/Region"].replace("Lancs","England")
    df["Country/Region"] = df["Country/Region"].replace("Los","United State")
    df["Country/Region"] = df["Country/Region"].replace("Margarita","Venezuela")
    df["Country/Region"] = df["Country/Region"].replace("NSW","Australia")
    df["Country/Region"] = df["Country/Region"].replace("Pacific","Paraguay")
    df["Country/Region"] = df["Country/Region"].replace("PE","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Queensland","Australia")
    df["Country/Region"] = df["Country/Region"].replace("Rhode","United State")
    df["Country/Region"] = df["Country/Region"].replace("Rhodesia","Zimbabwe")
    df["Country/Region"] = df["Country/Region"].replace("Trento","Italy")
    df["Country/Region"] = df["Country/Region"].replace("Victoria","Australia")
    df["Country/Region"] = df["Country/Region"].replace("Vizcaya","Spain")
    df["Country/Region"] = df["Country/Region"].replace("Warks","England")
    df["Country/Region"] = df["Country/Region"].replace("Wantagh","wales")
    df["Country/Region"] = df["Country/Region"].replace("Washington","Wales")
    df["Country/Region"] = df["Country/Region"].replace("Wisconsin","United State")
    df["Country/Region"] = df["Country/Region"].replace("Norrbotten","Sweden")
    df["Country/Region"] = df["Country/Region"].replace("Covington","California")
    df["Country/Region"] = df["Country/Region"].replace("Corsica","France")
    df["Country/Region"] = df["Country/Region"].replace("Cundinamarca","Colombia")
    df["Country/Region"] = df["Country/Region"].replace("D.C Air","Hungary")
    df["Country/Region"] = df["Country/Region"].replace("Horley","England")
    df["Country/Region"] = df["Country/Region"].replace("Ilinois","India")
    df["Country/Region"] = df["Country/Region"].replace("Ivory","India")
    df["Country/Region"] = df["Country/Region"].replace("Lochgoilhead","Scotland")
    df["Country/Region"] = df["Country/Region"].replace("Lombok","Indonesia")
    df["Country/Region"] = df["Country/Region"].replace("Macedonia","Greece")
    df["Country/Region"] = df["Country/Region"].replace("Maharashtra","India")
    df["Country/Region"] = df["Country/Region"].replace("Marine","Morocco")
    df["Country/Region"] = df["Country/Region"].replace("Sardinia","Italy")
    df["Country/Region"] = df["Country/Region"].replace("U.S.","United State")
    df["Country/Region"] = df["Country/Region"].replace("UKBritish","United Kingdom")
    df["Country/Region"] = df["Country/Region"].replace("Saudi","Saudi Arabia")
    df["Country/Region"] = df["Country/Region"].replace("Sri","Siri lanka")
    df["Country/Region"] = df["Country/Region"].replace("Siberia","Russia")
    df["Country/Region"] = df["Country/Region"].replace("Sichuan","China")
    df["Country/Region"] = df["Country/Region"].replace("Sumatra","Indonesia")
    df["Country/Region"] = df["Country/Region"].replace("Veracruz","Mexico")
    df["Country/Region"] = df["Country/Region"].replace("Vermont","United State")
    df["Country/Region"] = df["Country/Region"].replace("Yukon","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Alakska","United State")
    df["Country/Region"] = df["Country/Region"].replace("Azuay","Ecuador")
    df["Country/Region"] = df["Country/Region"].replace("Gugarat","India")
    df["Country/Region"] = df["Country/Region"].replace("Irian","Indonesia")
    df["Country/Region"] = df["Country/Region"].replace("Jersey","Japan")
    df["Country/Region"] = df["Country/Region"].replace("Lorraine","France")
    df["Country/Region"] = df["Country/Region"].replace("Manmar","Mexico")
    df["Country/Region"] = df["Country/Region"].replace("Middlesex","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Mississipi","United State")
    df["Country/Region"] = df["Country/Region"].replace("Orly","France")
    df["Country/Region"] = df["Country/Region"].replace("Norfork","England")
    df["Country/Region"] = df["Country/Region"].replace("Para","Brazil")
    df["Country/Region"] = df["Country/Region"].replace("Roy","Brazil")
    df["Country/Region"] = df["Country/Region"].replace("Shetlands","Sweden")
    df["Country/Region"] = df["Country/Region"].replace("Sulu","Philippines")
    df["Country/Region"] = df["Country/Region"].replace("Tahiti","Taiwan")
    df["Country/Region"] = df["Country/Region"].replace("The","Taiwan")
    df["Country/Region"] = df["Country/Region"].replace("QC","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Qld.","Australia")
    df["Country/Region"] = df["Country/Region"].replace("Ryukyu","Japan")
    df["Country/Region"] = df["Country/Region"].replace("Val-de-Marne","France")
    df["Country/Region"] = df["Country/Region"].replace("Great","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Gulf","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Germany?","Germany")
    df["Country/Region"] = df["Country/Region"].replace("110","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("116","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("18","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("570","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Costa","Costa Rica")
    df["Country/Region"] = df["Country/Region"].replace("Azerbaijan\r\n\t\r\nBakou","Azerbaijan")
    df["Country/Region"] = df["Country/Region"].replace("England?","England")
    df["Country/Region"] = df["Country/Region"].replace("Covington/Hebron","United State")
    df["Country/Region"] = df["Country/Region"].replace("HIAir","Hungary")
    df["Country/Region"] = df["Country/Region"].replace("Western","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Cargo","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("OLD","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Mount","Argentina")
    df["Country/Region"] = df["Country/Region"].replace("Nuevo","Nigeria")
    df["Country/Region"] = df["Country/Region"].replace("Bakou","Azerbaijan")
    df["Country/Region"] = df["Country/Region"].replace("CADuncan","California")
    df["Country/Region"] = df["Country/Region"].replace("Khner","Kenya")
    df["Country/Region"] = df["Country/Region"].replace("Manatoba","Canada")
    df["Country/Region"] = df["Country/Region"].replace("Cheshire","England")
    df["Country/Region"] = df["Country/Region"].replace("Bavaria","Germany")
    df["Country/Region"] = df["Country/Region"].replace("Amsterdam","Netherlands")
    df["Country/Region"] = df["Country/Region"].replace("Wisconson","United State")
    df["Country/Region"] = df["Country/Region"].replace("Sierra","Sweden")
    df["Country/Region"] = df["Country/Region"].replace("Kent","Kenya")
    df["Country/Region"] = df["Country/Region"].replace("Gerona","Germany")
    df["Country/Region"] = df["Country/Region"].replace("Gilbert","Germany")
    df["Country/Region"] = df["Country/Region"].replace("325","Kenya")
    df["Country/Region"] = df["Country/Region"].replace("Napal","Nepal")
    df["Country/Region"] = df["Country/Region"].replace("Armenia","United State")
    df["Country/Region"] = df["Country/Region"].replace("Indian","India")
    df["Country/Region"] = df["Country/Region"].replace("American","America")
    df["Country/Region"] = df["Country/Region"].replace("Central","Colombia")
    df["Country/Region"] = df["Country/Region"].replace("New","Switzerland")
    df["Country/Region"] = df["Country/Region"].replace("Baangladesh","Brazil")
    df["Country/Region"] = df["Country/Region"].replace("Cardiff","Wales")
    df["Country/Region"] = df["Country/Region"].replace("Cocos","Australia")
    df["Country/Region"] = df["Country/Region"].replace("miles","morocco")
    df["Country/Region"] = df["Country/Region"].replace("Airlines","morocco")
    df["Country/Region"] = df["Country/Region"].replace("Bugaria","Bulgaria")
    df["Country/Region"] = df["Country/Region"].replace("Da","China")
    df["Country/Region"] = df["Country/Region"].replace("UAEGulf","China")
    df["Country/Region"] = df["Country/Region"].replace("Tusayan","Turkey")
    df["Country/Region"] = df["Country/Region"].replace("Zabul","Afghanistan")
    df["Country/Region"] = df["Country/Region"].replace("de","Denmark")
    df["Country/Region"] = df["Country/Region"].replace("Zulia","Venezuela")
    df["Country/Region"] = df["Country/Region"].replace("Yunan","China")

    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("??","Douglas")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("?139","Antonov")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("F","Fokker")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("Airship?","Antonov")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("L","Let")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("Hadley Page 137Jetstream I / Cessna 206N11360 /","Handley Page 137Jetstream I / Cessna 206N11360 /")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("Swallow\r\nSwallow?","Swallow")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("C","Cirrus")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("Unknown /","Douglas")
    df["Aircraft Manufacturer"] = df["Aircraft Manufacturer"].replace("NC21V","Sikorsky")

    df["Aircraft"] = df["Aircraft"].replace("Sepecat Juguar A?","Sepecat Juguar A")
    df["Aircraft"] = df["Aircraft"].replace("?139","Antonov 32")
    df["Aircraft"] = df["Aircraft"].replace("Airship?","Antonov 32")
    df["Aircraft"] = df["Aircraft"].replace("Zeppelin L 8 (airship)?","Zeppelin L 8 (airship)")
    df["Aircraft"] = df["Aircraft"].replace("Pitcairns PA 6?","Pitcairns PA 6")
    df["Aircraft"] = df["Aircraft"].replace("Antonov 32?","Antonov 32")
    df["Aircraft"] = df["Aircraft"].replace("Mi 8?","Mi 8")
    df["Aircraft"] = df["Aircraft"].replace("Boeing Vertol CH 47 (helicopter)?","Boeing Vertol CH 47 (helicopter)")
    df["Aircraft"] = df["Aircraft"].replace("L Hudson?","L Hudson")
    df["Aircraft"] = df["Aircraft"].replace("Zeppelin L 43 (airship)?","Zeppelin L 43 (airship)")
    df["Aircraft"] = df["Aircraft"].replace("Douglas DC 4?","Douglas DC 4")
    df["Aircraft"] = df["Aircraft"].replace("Antonov AN 26?","Antonov AN 26")
    df["Aircraft"] = df["Aircraft"].replace("Antonov AN 32?","Antonov AN 32")
    df["Aircraft"] = df["Aircraft"].replace("Doublas Dc 3?","Doublas Dc 3")
    df["Aircraft"] = df["Aircraft"].replace("Consolidated Liberator?","Consolidated Liberator")
    df["Aircraft"] = df["Aircraft"].replace("Hadley Page 137Jetstream I / Cessna 206N11360 ...","Handley Page 137Jetstream I / Cessna 206N11360 ...")
    df["Aircraft"] = df["Aircraft"].replace("Swallow\r\nSwallow?","Swallow TP")
    df["Aircraft"] = df["Aircraft"].replace("C 47(DC","Cirrus 47(DC")
    df["Aircraft"] = df["Aircraft"].replace("Mil Mi 8?","Mil Mi 8")
    df["Aircraft"] = df["Aircraft"].replace("Curtiss C 46 Commando?","Curtiss C 46 Commando")
    df["Aircraft"] = df["Aircraft"].replace("Zeppelin L 59 (airship)?","Zeppelin L 59 (airship)")
    df["Aircraft"] = df["Aircraft"].replace("Antonov AN 12?","Antonov AN 12")
    df["Aircraft"] = df["Aircraft"].replace("Boeing CH 47 Chinook?","Boeing CH 47 Chinook")
    df["Aircraft"] = df["Aircraft"].replace("Curtiss seaplane?","Curtiss seaplane")
    df["Aircraft"] = df["Aircraft"].replace("Sikorsky S 38B?","Sikorsky S 38B")
    df["Aircraft"] = df["Aircraft"].replace("Zeppelin L 70 (airship)?","Zeppelin L 70 (airship)")
    df["Aircraft"] = df["Aircraft"].replace("Caproni Ca.48?	","Caproni Ca.48")
    df["Aircraft"] = df["Aircraft"].replace("Unknown / Unknown?","Douglas DC 4")
    df["Aircraft"] = df["Aircraft"].replace("Siebel Si 204?","Siebel Si 204")
    df["Aircraft"] = df["Aircraft"].replace("Zeppelin L 23 (airship)?","Zeppelin L 23 (airship)")
    df["Aircraft"] = df["Aircraft"].replace("Lockheed 18 56 Lodestar?","Lockheed 18 56 Lodestar")
    df["Aircraft"] = df["Aircraft"].replace("Zeppelin L 53 (airship)?","Zeppelin L 53 (airship)")
    df["Aircraft"] = df["Aircraft"].replace("Consolidated B 24?","Consolidated B 24")
    df["Aircraft"] = df["Aircraft"].replace("Bell Huey UH 1H?","Bell Huey UH 1H?")
    df["Aircraft"] = df["Aircraft"].replace("Douglas DC 3?","Douglas DC 3")		
    df["Aircraft"] = df["Aircraft"].replace("Lisunov Li 2?","Lisunov Li 2")	
    df["Aircraft"] = df["Aircraft"].replace("Douglas C 47?","Douglas C 47")
    df["Aircraft"] = df["Aircraft"].replace("Loening C W Air Yaht?","Loening C W Air Yaht")
    df["Aircraft"] = df["Aircraft"].replace("?NC21V","Sikorsky S-38B")
    df["Aircraft"] = df["Aircraft"].replace("Mil Mi 8T (helicopter)?","Mil Mi 8T (helicopter)")
    df["Aircraft"] = df["Aircraft"].replace("Northrop F 5A?","Northrop F 5A")
    df["Aircraft"] = df["Aircraft"].replace("Lockheed Hudson?","Lockheed Hudson")
    df["Aircraft"] = df["Aircraft"].replace("Boeing 707 336C7OHelicopter?Antonov AN 12Dougl...","Boeing 707 336C7OHelicopterAntonov AN 12Dougl...")
    
    df["Location"] = df["Location"].replace("BakouAzerbaijan\r\n\t\r\nBakou","Bakou Azerbaijan")
    df["Location"] = df["Location"].replace("Near Shensi China?","Near Shensi China")
    df["Location"] = df["Location"].replace("Pao Ting Fou China?","Pao Ting Fou China")
    df["Location"] = df["Location"].replace("Tawang India\tPawan","Tawang India Pawan")   
    return df

try:
    df = load_data()
    
    st.title("AIR CRASH APP")
    
    filters = {
        "Country/Region": df["Country/Region"].unique(),
        "Aircraft Manufacturer": df["Aircraft Manufacturer"].unique(),
        "Aircraft": df["Aircraft"].unique(),
        "Location": df["Location"].unique(),
        "Operator": df["Operator"].unique(),
        "Ground": df["Ground"].unique(),
        "Fatalities (air)": df["Fatalities (air)"].unique(),
        "Aboard": df["Aboard"].unique(),
    }

    selected_filters = {}

    for key, options in filters.items():
        selected_filters[key] = st.sidebar.multiselect(key,options)

    filtered_df = df.copy()

    for key, selected_values in selected_filters.items():
        if selected_values:
            filtered_df = filtered_df[filtered_df[key].isin(selected_values)]

    st.markdown(
        """
        <style>
            /* Sidebar background */
            [data-testid="stSidebar"] {
                background-color:
    #1f3b4d;  /* Dark blue */
            }

        </style>
        """,
        unsafe_allow_html=True
    )

    # sidebar content
    st.sidebar.title("AIR CRASH APP")

    # section 2
    Air_crashes = len(filtered_df)
    periods_crashes = len(filtered_df)
    months_crashes = len(filtered_df)
    operator_crashes = len(filtered_df)
    average_aboard = filtered_df["Aboard"].mean()
    average_fatalities = filtered_df["Fatalities (air)"].mean()
    decade_crashes = len(filtered_df)
    quarter_crashes = len(filtered_df)
    Location_crashes = len(filtered_df)
    manufacturer_crashes = len(filtered_df)

    st.write("### QUICK DISPLAY OF AIR CRASHES")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Air_crashes: ",Air_crashes)
    with col2:
        st.metric("average_aboard: ",f"{average_aboard:,.2f}")
    with col3:
        st.metric("average_fatalities: ",f"{average_fatalities:,.2f}")

    st.write("### Analysis findings")

    import altair as alt

    st.write("")
    temp_1 = df["Country/Region"].value_counts().reset_index().head(10)
    temp_1.columns = ["Country/Region","Aircraft"]
    st.dataframe(temp_1)

       
    chart_1 = alt.Chart(temp_1).mark_bar().encode(
        x=alt.X("Aircraft:Q"),
        y=alt.Y("Country/Region:N"),
        color=alt.Color("Country/Region:N" , legend=None)
          
    ).properties(
        height = 250,
        title = "Top 10 countries by Air crashes"
    )
            
    # display the chart
    st.altair_chart(chart_1, use_container_width=True)
    
    temp_2 = df["Year"].value_counts().reset_index().head(10)
    temp_2.columns = ["Year","Aircraft"]
    st.dataframe(temp_2)

    chart_2 = alt.Chart(temp_2).mark_line(point=True).encode(
        x=alt.X("Year:O"),
        y=alt.Y("Aircraft:Q"),
        tooltip=['Year','Aircraft']    
    ).properties(
        title = "Yearly air crashes trend"
    )
    st.altair_chart(chart_2,use_container_width=True)
    

  
    temp_3 = df["Month"].value_counts().reset_index().head(10)
    temp_3.columns = ["Month","Aircraft"]
    st.dataframe(temp_3)

    chart_3 = alt.Chart(temp_3).mark_line(point=True).encode(
        x=alt.X("Month:O"),
        y=alt.Y("Aircraft:Q"),
        tooltip=['Month','Aircraft'] 
    ).properties(
        title = "Monthly distribution of crashees"
    )
    st.altair_chart(chart_3,use_container_width=True)

    temp_4 = df["Operator"].value_counts().reset_index().head(10)
    temp_4.columns = ["Operator","Aircraft"]
    st.dataframe(temp_4)

    chart_4 = alt.Chart(temp_4).mark_area().encode(
        x="Aircraft:Q",
        y=alt.Y("Operator:N",sort='-x'),
        tooltip=['Operator','Aircraft']
    ).properties(
        title = "Top 10 operators by air crashes"
    )
    st.altair_chart(chart_4,use_container_width=True)

    temp_5 = df.groupby("Year")["Aboard"].mean().reset_index()
    st.dataframe(temp_5)

       
    chart_5 = alt.Chart(temp_5).mark_boxplot().encode(
        x="Year:O",
        y="Aboard:Q",
        tooltip=["Year","Aboard"]   
    ).properties(
        height = 400,
        width = 900,
        title = "Distribution of people aboard per crash"
    )
    chart_5

    
    temp_6 = df.groupby("Decade")["Fatalities (air)"].mean().reset_index()
    st.dataframe(temp_6)

       
    chart_6 = alt.Chart(temp_6).mark_bar().encode(
        x="Decade:O",
        y="Fatalities (air):Q",
        tooltip=["Decade","Fatalities (air)"]   
    ).properties(
        height = 400,
        width = 600,
        title = "Average fatalities per crash by decade"
    )
    chart_6

    temp_7 = df.groupby("Quarter").size().reset_index(name="crash_count")
    temp_7.columns= ["Quarter","crash_count"]
    st.dataframe(temp_7)

    chart_7 = alt.Chart(temp_7).mark_arc().encode(
        theta="crash_count",
        color="Quarter",
        tooltip=["crash_count","Quarter"]
    ).properties(
    title="proportion of crashes by quarter"
    )
    chart_7


    temp_8 =  df["Location"].value_counts().reset_index().head(10)
    temp_8.columns = ["Location","Aircraft"]
    st.dataframe(temp_8)

       
    chart_8 = alt.Chart(temp_8).mark_bar().encode(
        x=alt.X("Aircraft:Q"),
        y=alt.Y("Location:N",sort='-x'),
        tooltip=["Location","Aircraft"]   
    ).properties(
        height = 700,
        width = 400,
        title = "Location per crashes"
    )
    chart_8
    
    crashes_per_decade = df.groupby("Decade").size().reset_index(name="crash count")
    peak_decade = crashes_per_decade.loc[crashes_per_decade["crash count"].idxmax()]
    recent_decade = crashes_per_decade.iloc[-1]
    decrease_pct = ((peak_decade["crash count"] - recent_decade["crash count"]) / peak_decade["crash count"]) * 100
    
    temp_9 = crashes_per_decade.copy()
    st.dataframe(temp_9)

    bars = alt.Chart(temp_9).mark_bar().encode(
        x=alt.X("Decade:N",sort=None),
        y=alt.Y("crash count:Q"),
        tooltip=["Decade","crash count"]
    )

    line = alt.Chart(temp_9).mark_line().encode(
        x=alt.X("Decade:N"),
        y=alt.Y("crash count"),
        tooltip=["Decade","crash count"]
    )

    combo_chart = (bars + line).properties(
        title=f"Air crashes per decade({decrease_pct:.1f}% from peak to recent)",
        width=700
    )
    combo_chart

    temp_10 =  df["Aircraft Manufacturer"].value_counts().reset_index().head(10)
    temp_10.columns = ["Aircraft Manufacturer","Aircraft"]
    st.dataframe(temp_10)

       
    chart_10 = alt.Chart(temp_10).mark_bar().encode(
        x=alt.X("Aircraft Manufacturer:N",sort='-y'),
        y=alt.Y("Aircraft:Q"),
        color=alt.Color("Aircraft Manufacturer:N",legend=None),
        tooltip=["Aircraft Manufacturer","Aircraft"]   
    ).properties(
        width = 700,
        height=400,
        title = "Aircraft crashes by manufacturer"
    )
    chart_10
    

    # display the data
    st.dataframe(filtered_df)

except Exception as e:
    st.error("Error: check error details")

    with st.expander("error details"):
        st.code(str(e))