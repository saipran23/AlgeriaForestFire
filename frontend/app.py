
import streamlit as st

# -----------------------------------------
# Page Configuration
# -----------------------------------------

st.set_page_config(
    page_title="Algeria Forest Fire | FWI Guide",
    page_icon="🔥",
    layout="wide"
)

# -----------------------------------------
# Application Header
# -----------------------------------------

st.title("🔥 Algeria Forest Fire Prediction System")

st.subheader("Understanding the Fire Weather Index (FWI)")

st.markdown("""
Welcome to the Algeria Forest Fire Prediction System.

This application is based on the **Algeria Forest Fire Dataset**
and Machine Learning techniques.

The primary objective of this project is to understand the
relationship between meteorological conditions, forest fuel
moisture indicators and fire behaviour.

The project uses regression techniques to estimate the
**Fire Weather Index (FWI)** from environmental parameters.
""")

st.divider()

# -----------------------------------------
# What is FWI?
# -----------------------------------------

st.header("1. What is Fire Weather Index (FWI)?")

st.markdown("""
The **Fire Weather Index (FWI)** is a numerical indicator
developed as part of the Canadian Forest Fire Weather Index
System.

It is used to estimate the potential intensity of forest fires
based on weather conditions and the moisture content of
different forest fuel layers.

FWI combines information from several components that
represent the moisture condition of forest fuels and the
potential spread and intensity of a fire.

A higher FWI generally indicates greater potential for
intense fire behaviour under the observed conditions.

FWI is not a direct measurement of fire probability.
It indicates potential fire behaviour under given
environmental conditions.
""")

st.info("""
**Objective of this project:** Use historical forest fire
and weather observations from Algeria to train a regression
model that estimates the Fire Weather Index.
""")

# -----------------------------------------
# Dataset Information
# -----------------------------------------

st.header("2. About the Algeria Forest Fire Dataset")

st.markdown("""
The Algeria Forest Fire Dataset contains meteorological
observations and Fire Weather Index System measurements
collected from two regions of Algeria:

- Bejaia Region
- Sidi-Bel Abbes Region

The dataset includes weather measurements, fuel moisture
codes, fire behaviour indicators, fire classification and
geographical region information.

These observations can be used to study the relationship
between environmental conditions and forest fire behaviour.

**Machine Learning problem:** Regression

**Target variable:** FWI (Fire Weather Index)
""")

# -----------------------------------------
# Input Feature Explanations
# -----------------------------------------

st.header("3. Detailed Explanation of Input Parameters")

st.markdown("""
The following parameters are used as independent variables
(features) in the dataset. Each parameter represents a
different environmental condition or fire-related indicator.
""")

# Temperature
with st.expander("3.1 Temperature (°C)", expanded=True):
    st.markdown("""
    **Full Name:** Atmospheric Temperature

    **Unit:** Degrees Celsius (°C)

    **Description:**

    Temperature measures the degree of hotness or coldness
    of the surrounding atmosphere.

    It is an important meteorological factor affecting
    forest fire behaviour.

    **Effect on Forest Fires:**

    - Higher temperatures can increase the drying of
      vegetation and forest fuels.
    - Dry vegetation can become easier to ignite.
    - Temperature influences the moisture conditions
      represented by forest fuel moisture indicators.

    **Example:** A temperature of 35°C indicates warmer
    atmospheric conditions than a temperature of 20°C.
    """)

# Relative Humidity
with st.expander("3.2 Relative Humidity (RH)"):
    st.markdown("""
    **Full Name:** Relative Humidity

    **Unit:** Percentage (%)

    **Description:**

    Relative Humidity represents the amount of water vapour
    present in the air compared with the maximum amount
    the air can hold at the same temperature.

    **Effect on Forest Fires:**

    - High relative humidity generally helps maintain
      moisture in vegetation.
    - Low relative humidity encourages drying of
      forest fuels.
    - Dry fuels are generally more susceptible to ignition.

    **Example:** RH of 30% represents drier atmospheric
    conditions than RH of 80%.
    """)

# Wind Speed
with st.expander("3.3 Wind Speed (Ws)"):
    st.markdown("""
    **Full Name:** Wind Speed

    **Unit:** Kilometres per hour (km/h)

    **Description:**

    Wind speed measures how quickly air moves through
    the atmosphere.

    **Effect on Forest Fires:**

    - Wind supplies oxygen to a fire.
    - Wind can increase the rate of fire spread.
    - Wind can carry burning embers to nearby vegetation.
    - Strong winds can make fire behaviour more difficult
      to control.

    **Example:** Wind speed of 25 km/h represents stronger
    wind conditions than 5 km/h.
    """)

# Rainfall
with st.expander("3.4 Rainfall (Rain)"):
    st.markdown("""
    **Full Name:** Rainfall

    **Unit:** Millimetres (mm)

    **Description:**

    Rainfall represents the amount of precipitation
    received over a particular period.

    **Effect on Forest Fires:**

    - Rain increases moisture in vegetation and forest fuels.
    - Moist forest fuels are generally harder to ignite.
    - Extended dry periods can increase fuel dryness.

    **Example:** Rainfall of 0 mm indicates no recorded
    rainfall for the observation period.
    """)

# FFMC
with st.expander("3.5 Fine Fuel Moisture Code (FFMC)"):
    st.markdown("""
    **Full Name:** Fine Fuel Moisture Code

    **Unit:** Dimensionless index

    **Description:**

    FFMC represents the moisture content of litter and
    other fine fuels in the forest layer.

    These fuels include:

    - Dry leaves
    - Small twigs
    - Fine dead vegetation

    **Effect on Forest Fires:**

    - Higher FFMC generally indicates drier fine fuels.
    - Dry fine fuels ignite more easily.
    - FFMC is associated with the ease of ignition
      and initial fire spread.

    **Interpretation:** Higher FFMC values generally
    indicate more favourable conditions for ignition.
    """)

# DMC
with st.expander("3.6 Duff Moisture Code (DMC)"):
    st.markdown("""
    **Full Name:** Duff Moisture Code

    **Unit:** Dimensionless index

    **Description:**

    DMC represents the average moisture content of
    loosely compacted organic material beneath the
    forest surface.

    This layer includes partially decomposed organic
    material and duff.

    **Effect on Forest Fires:**

    - Higher DMC indicates drier organic material.
    - Dry duff can contribute to sustained combustion.
    - DMC represents medium-term drying conditions
      in forest fuels.

    **Interpretation:** Higher DMC values generally
    indicate drier conditions in the duff layer.
    """)

# DC
with st.expander("3.7 Drought Code (DC)"):
    st.markdown("""
    **Full Name:** Drought Code

    **Unit:** Dimensionless index

    **Description:**

    DC represents the moisture content of deep,
    compact organic layers in the forest.

    It provides an indication of long-term drying
    conditions.

    **Effect on Forest Fires:**

    - Higher DC indicates drier deep organic layers.
    - It is associated with prolonged drying.
    - Dry deep organic material can support
      persistent burning.

    **Interpretation:** Higher DC values generally
    indicate more severe long-term drying conditions.
    """)

# ISI
with st.expander("3.8 Initial Spread Index (ISI)"):
    st.markdown("""
    **Full Name:** Initial Spread Index

    **Unit:** Dimensionless index

    **Description:**

    ISI represents the potential rate of fire spread
    based on wind speed and fine fuel moisture conditions.

    It combines information from wind and FFMC.

    **Effect on Forest Fires:**

    - Higher wind speed can increase ISI.
    - Drier fine fuels can increase ISI.
    - Higher ISI generally indicates greater potential
      for rapid fire spread.

    **Interpretation:** Higher ISI values indicate
    greater potential initial fire spread.
    """)

# BUI
with st.expander("3.9 Buildup Index (BUI)"):
    st.markdown("""
    **Full Name:** Buildup Index

    **Unit:** Dimensionless index

    **Description:**

    BUI represents the amount of fuel available for
    combustion based on the moisture conditions represented
    by DMC and DC.

    **Effect on Forest Fires:**

    - Higher BUI generally indicates drier deeper fuel layers.
    - It represents the potential contribution of
      accumulated forest fuels to fire intensity.
    - It is used together with ISI in calculating FWI.

    **Interpretation:** Higher BUI values generally indicate
    greater potential fuel availability for combustion.
    """)

# Classes
with st.expander("3.10 Classes"):
    st.markdown("""
    **Full Name:** Fire Classification

    **Description:**

    Classes represents the fire classification associated
    with the observations in the dataset.

    It is a categorical feature, rather than a physical
    meteorological measurement.

    In the original dataset, this feature distinguishes
    observations associated with fire and not-fire conditions.

    **Machine Learning Usage:**

    The categorical values must be converted into numerical
    values before being used in a regression model.

    **Important:** The numerical encoding must match the
    encoding applied during model training.
    """)

# Region
with st.expander("3.11 Region"):
    st.markdown("""
    **Full Name:** Geographical Region

    **Description:**

    Region identifies the geographical location associated
    with the observation.

    The Algeria Forest Fire Dataset includes observations
    from two regions:

    - Bejaia
    - Sidi-Bel Abbes

    **Machine Learning Usage:**

    Region is a categorical variable and must be encoded
    numerically before model training.

    **Important:** Use the same region encoding during
    prediction as was used during training.
    """)

st.divider()

# -----------------------------------------
# How FWI Components Work
# -----------------------------------------

st.header("4. How FWI Components Work Together")

st.markdown("""
The Fire Weather Index System uses different components
to represent fuel moisture and potential fire behaviour.

The main relationships are:
""")

st.markdown("""
**Fuel Moisture Codes:**

- FFMC – Fine fuel moisture.
- DMC – Medium-depth organic layer moisture.
- DC – Deep organic layer moisture.

**Fire Behaviour Indices:**

- ISI – Initial potential rate of fire spread.
- BUI – Available fuel buildup indicator.
- FWI – Overall potential fire intensity indicator.
""")

st.markdown("""
The FWI calculation uses ISI and BUI. These components
are derived through the Fire Weather Index System.

The Machine Learning model in this project learns the
relationship between the selected dataset features and
the target FWI from historical observations.
""")

# -----------------------------------------
# Machine Learning Methodology
# -----------------------------------------

st.header("5. Machine Learning Methodology")

st.markdown("""
This project uses a supervised Machine Learning approach.

**1. Data Collection**

The Algeria Forest Fire Dataset is used as the source
of historical observations.

**2. Data Preprocessing**

Missing values, categorical variables and feature formats
are handled before model training.

**3. Feature Selection**

Relevant environmental and fire-related features are
selected as independent variables.

**4. Feature Scaling**

StandardScaler is used to standardize the numerical
features according to the training data.

**5. Model Training**

Ridge Regression is trained using the processed features
to learn the relationship between the input variables
and FWI.

**6. Prediction**

The trained model generates a numerical estimate of FWI
for new observations.
""")

# -----------------------------------------
# Important Notes
# -----------------------------------------

st.header("6. Important Information for Users")

st.warning("""
- FWI is an indicator of potential fire behaviour,
  not a direct probability of fire occurrence.
- Predictions depend on the quality of the training dataset.
- The model provides estimates and may not represent
  actual local fire conditions.
- Historical relationships learned from Algeria data
  may not generalize to other geographical regions.
- Machine Learning predictions should not replace
  official fire danger assessments.
""")

# -----------------------------------------
# Footer
# -----------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center; color:gray;">

    <h4>Algeria Forest Fire Prediction System</h4>

    <p>Machine Learning Based FWI Estimation</p>

    <p>Developed using Python, Scikit-learn, Flask and Streamlit</p>

</div>
""", unsafe_allow_html=True)
