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

.. figure:: figures/ExampleThicknessAbsorptance.png
   :alt: Absorptance as a function of the layer thickness
   :align: center
   :width: 80%

   Absorptance of the absorbers as a function of the wavelength, for the
   different layer thicknesses.

.. figure:: figures/ExampleThicknessCurrent.png
   :alt: Photocurrent as a function of the layer thickness
   :align: center
   :width: 80%

   Short-circuit current density of the absorbers as a function of the layer
   thickness.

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

.. figure:: figures/ExampleTiltEnergyYield.png
   :alt: Energy yield as a function of the module tilt
   :align: center
   :width: 80%

   Energy yield as a function of the module tilt.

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

.. figure:: figures/ExampleSBRdaily.png
   :alt: Daily results with and without the sub-bandgap reflector
   :align: center
   :width: 80%

   Results for a single day, with and without the sub-bandgap reflector.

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

.. figure:: figures/ExampleThermalModels.png
   :alt: Comparison of the thermal models
   :align: center
   :width: 80%

   Comparison of the Ross, SAPM and Fuentes thermal models.

Example 7: Comparison of 2T and 4T configuration
---------------------------------------

This example compares the performance of a 2T and 4T module, and
plots the monthly generated electricity. Since 4T modules do not require
current matching, they have a larger energy yield.
It should be realized that it is assumed both configurations have
the same optical and electrical performances, which is often not the case.
For more details on this comparison, `this publication <https://doi.org/10.1002/pip.70066>`__ can be studied.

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

.. figure:: figures/ExampleConfigurationComparison.png
   :alt: Comparison of the terminal configurations
   :align: center
   :width: 80%

   Comparison of the 2T and 4T configuration.