Examples
========

This page shows six example studies that demonstrate how to use the
modelling framework. Each example includes the Python script used to run the
study and the main results. The first examples vary a single parameter of the
device or the module, and the later examples compare different models of the
framework.

.. contents:: On this page
   :local:
   :depth: 2

Example 1: Effect of the layer thickness
----------------------------------------

This example shows how the thickness of a layer in the device influences its
performance. The thickness of perovskite is varied from 250 to 500 nm,
using the sweep option of the configuration file. For every thickness, the
optical model calculates the absorptance, from which the photocurrent of each
absorber and the energy yield follow.

Python code
~~~~~~~~~~~

The script below runs the study. The file is stored in
``docs/example_scripts/runExampleVaryThickness.py``.

.. literalinclude:: example_scripts/runExampleVaryThickness.py
   :language: python
   :linenos:
   :caption: runExampleVaryThickness.py

You can also download the script: :download:`runExampleVaryThickness.py <example_scripts/runExampleVaryThickness.py>`.

Results
~~~~~~~

After executing the script, the figures below will be plotted.

The first results is the effect of the perovskite thickness on the spectral absorptance.
As can be seen in the figure, the absorptance of the perovskite subcell in the wavelength 
region 500-750 increases with larger wavelengths.
In contrast, the absorptance of the silicon subcell decreases in this spectral range, as the
layers above become less transparant.

.. figure:: figures/ExampleThicknessAbsorptance.png
   :alt: Absorptance as a function of the layer thickness
   :align: center
   :width: 80%

   Absorptance of the absorbers as a function of the wavelength, for the
   different layer thicknesses.

The optimal thickness depends largely on when the top and bottom cell are current matched.
The figure below shows the average absorbed current of both subcells for the different thicknesses, indicating
that the subcells are best matched when the thickness is around 360 nm.
It should be realized, however, that this is the annual average value, and mismatched can still occur for certain hours.

.. figure:: figures/ExampleThicknessCurrent.png
   :alt: Photocurrent as a function of the layer thickness
   :align: center
   :width: 80%

   Short-circuit current density of the absorbers as a function of the layer
   thickness.

As a final result, the figure below shows the energy yield for different thicknesses.
For this case study, the optimal thickness is 350 nm, as this thickness is closest to the point where
the subcells are matched.

.. figure:: figures/ExampleThicknessYield.png
   :alt: Energy yield as a function of the layer thickness
   :align: center
   :width: 80%

   Energy yield as a function of the layer thickness.

Example 2: Effect of the module tilt
------------------------------------

This example shows how the tilt of the module influences the energy yield. The
tilt is varied from 10 to 40 degrees, and all other settings are kept
the same. It also shows how the spectral irradiance on the module changes with
the tilt.

Python code
~~~~~~~~~~~

The script below runs the study. The file is stored in
``docs/example_scripts/runExampleVaryTilt.py``.

.. literalinclude:: example_scripts/runExampleVaryTilt.py
   :language: python
   :linenos:
   :caption: runExampleVaryTilt.py

You can also download the script: :download:`runExampleVaryTilt.py <example_scripts/runExampleVaryTilt.py>`.

Results
~~~~~~~
The script will plot two figures.
The first figure, as shown below, will plot the energy yield for different module tilts.
For this test case, the optimal tilt is 30 degrees, as it receives the most irradiance with this angle.

.. figure:: figures/ExampleTiltEnergyYield.png
   :alt: Energy yield as a function of the module tilt
   :align: center
   :width: 80%

   Energy yield as a function of the module tilt.

To better show how the received irradiance is affected by the module tilt, the figure below shows the received
spectral irradiation, integrated over the entire year, at different tilts.
It can be seen that change in irradiance is largest in the wavelength range 600-650 nm and 800-850 nm.

.. figure:: figures/ExampleTiltSpectralIrradiance.png
   :alt: Spectral irradiance on the module for different tilts
   :align: center
   :width: 80%

   Spectral irradiance on the module for different tilts.

Example 3: Effect of a sub-bandgap reflector
--------------------------------------------

This example studies the effect of a sub-bandgap reflector (SBR) on the
performance of the module. Light with an energy below the bandgap of the
absorbers cannot be used, and heats up the module when it is absorbed. A
reflector for this light can therefore lower the temperature and increase the
energy yield. The example compares the module with and without the reflector.
As demonstrated in the Python code, the inputs before the themal model are adjusted
to model the effect of a SBR.
The example is based on this `this publication <https://doi.org/10.1039/d6se00463f>`__.

Python code
~~~~~~~~~~~

The script below runs the study. The file is stored in
``docs/example_scripts/runExampleSBR.py``.

.. literalinclude:: example_scripts/runExampleSBR.py
   :language: python
   :linenos:
   :caption: runExampleSBR.py

You can also download the script: :download:`runExampleSBR.py <example_scripts/runExampleSBR.py>`.

Results
~~~~~~~
Once the script is run, the following figures will be generated.
The first figure shows the difference in daily trend between the two cases.
The SBR-case has a lower module temperature in the middle of the day.
This leads then to a slighly higher output power.

.. figure:: figures/ExampleSBRdaily.png
   :alt: Daily results with and without the sub-bandgap reflector
   :align: center
   :width: 80%

   Results for a single day, with and without the sub-bandgap reflector.

To quantify the impact of SBR on the annual performance, the figure below shows
annual energy yield and box plots of the module temperatures.
It can be seen that the module with SBR only has a slighly larger energy yield,
and the biggest impact is the lower extreme temperatures.

.. figure:: figures/ExampleSBRtotal.png
   :alt: Total results with and without the sub-bandgap reflector
   :align: center
   :width: 80%

   Total results for the full year, with and without the sub-bandgap
   reflector.

Example 4: Comparison of tracking modes
---------------------------------------

This example compares the energy yield of a fixed module with the yield of
modules with different tracking systems. The tracking modes are described in
the :doc:`Illumination` model. For every mode, the orientation of the module is
recalculated for each hour, and all other settings are the same.

Python code
~~~~~~~~~~~

The script below runs the study. The file is stored in
``docs/example_scripts/runExampleCompareTracking.py``.

.. literalinclude:: example_scripts/runExampleCompareTracking.py
   :language: python
   :linenos:
   :caption: runExampleCompareTracking.py

You can also download the script: :download:`runExampleCompareTracking.py <example_scripts/runExampleCompareTracking.py>`.

Results
~~~~~~~
The script produces the figure below.
On the left, you can see the received irradiance for the different tracking systems on January 1st.
While east-west tracking improves the received irradiance in the morning and evening (compared to the fixed system),
it has a lower irradiance in the middle of the day, as it is horizontal at midday.
The Dual axis tracking system received the most irradiance, as it always facing the sun.
As result, the annual energy yield is highest for the dual axis system (in the right).

.. figure:: figures/ExampleTracking.png
   :alt: Comparison of the energy yield for different tracking modes
   :align: center
   :width: 80%

   Energy yield for the different tracking modes.

Example 5: Comparison of illumination models
--------------------------------------------

This example compares the two illumination models: the simplified model and
the view-factor model (see :doc:`Illumination`). The view-factor model includes
the shading between module rows and the mounting height, while the simplified
model does not. The same device and settings are simulated with both models,
so the difference in the results is caused by the illumination model alone.

Python code
~~~~~~~~~~~

The script below runs the study. The file is stored in
``docs/example_scripts/runExampleCompareIllumination.py``.

.. literalinclude:: example_scripts/runExampleCompareIllumination.py
   :language: python
   :linenos:
   :caption: runExampleCompareIllumination.py

You can also download the script: :download:`runExampleCompareIllumination.py <example_scripts/runExampleCompareIllumination.py>`.

Results
~~~~~~~
The script plots the received spectral irradiance on the front and rear side of the module
for both illumination models.
It can be seen that the front irradiance is very similar, but the view factor model
predicts significantly less irradiance on the rear side.

.. figure:: figures/ExampleIlluminationModels.png
   :alt: Comparison of the simplified and the view-factor illumination models
   :align: center
   :width: 80%

   Comparison of the simplified and the view-factor illumination models.

Example 6: Comparison of thermal models
---------------------------------------

This example compares the temperature models of the thermal model: Ross, SAPM
and Fuentes (see :doc:`ThermalModel`). The same device, location and
irradiance are used for all models, so the differences in the module
temperature and in the energy yield are caused by the thermal model alone.

Python code
~~~~~~~~~~~

The script below runs the study. The file is stored in
``docs/example_scripts/runExampleCompareThermalModels.py``.

.. literalinclude:: example_scripts/runExampleCompareThermalModels.py
   :language: python
   :linenos:
   :caption: runExampleCompareThermalModels.py

You can also download the script: :download:`runExampleCompareThermalModels.py <example_scripts/runExampleCompareThermalModels.py>`.

Results
~~~~~~~
The script produces the figure below, which shows the daily trend for the
output power and module temperature on the first and second of June.
It can be seen how the thermal models predict different temperatures, which
in turn affect the output power.

.. figure:: figures/ExampleThermalModels.png
   :alt: Comparison of the thermal models
   :align: center
   :width: 80%

   Comparison of the Ross, SAPM and Fuentes thermal models.

Example 7: Comparison of 2T and 4T configuration
---------------------------------------

This example compares the performance of a 2T and 4T module, and
plots the monthly generated electricity. As the 4T module consists of
two submodules, two values should be provided for the module dimensions.
The first describes the top module, the second the bottom module.


Python code
~~~~~~~~~~~

The script below runs the study. The file is stored in
``docs/example_scripts/runExampleCompareThermalModels.py``.

.. literalinclude:: example_scripts/runExampleCompare2T4T.py
   :language: python
   :linenos:
   :caption: runExampleCompare2T4T.py

You can also download the script: :download:`runExampleCompare2T4T.py <example_scripts/runExampleCompare2T4T.py>`.

Results
~~~~~~~
The script produces this bar plot that shows the energy yield
of the 2T and 4T modules in each month.
Since 4T modules do not require
current matching, they have a larger energy yield.
It should be realized that it is assumed both configurations have
the same optical and electrical performances, which is often not the case.
For more details on this comparison, `this publication <https://doi.org/10.1002/pip.70066>`__ can be studied.

.. figure:: figures/ExampleConfigurationComparison.png
   :alt: Comparison of the terminal configurations
   :align: center
   :width: 80%

   Comparison of the 2T and 4T configuration.