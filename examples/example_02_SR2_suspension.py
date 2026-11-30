"""
===========
Suspensions
===========

.. warning::

    Documentation under construction
    This section is incomplete and subject to change.

Using the data class instances declared previously, this tutorial
first illustrates how to declare the objects representing the rigid bodies
and how to assemble them into a suspension. Next, it describes how to calculate
the frequencies and shapes of resonance modes and how to generate interactive
3D animations of such modes.
"""

# %%
# Import libraries
# ----------------------------
# The first libraries in the list are Gwsus and the data classes defined
# in the previous tutorial. The other two are for printing information
# on the suspension and to generates an interactive 3D animation of the
# resonance modes:
import gwsus as sus
import example_01_SR2_data as data
from gwsus import info
from gwsus import anime

# %%
# The next instruction sets the verbosity level:
info.VERBOSITY_LEVEL = 1

# %%
# Different values are for obtaining different amounts of information
# during the calculation. With level ``0`` only the essential is given.
# With value ``1``, a larger but still moderate amount is printed.
# And with level ``2``, the methods produce even a larger amount of information
# for the purposes of troubleshooting. This constant is declared with default
# value of ``1`` in the library ``info``. When another value is required
# it must be set after loading such a library.

# %%
# Suspension instance
# -------------------
# First, the suspension is simply declared with its name:
SR2 = sus.Suspension("SR2")

# %%
# Component instances
# -------------------
# The following step is to create the body instances by passing to the constructor
# their respective names and data classes created in the previous tutorial. Notice that
# different constructors are used for the ground, GAS filters and rigid
# bodies without internal springs.
GND = sus.Ground("GND", data.GND)

F1 = sus.GASFilter("F1", data.F1)
BF = sus.GASFilter("BF", data.BF)

IM = sus.RigidBody("IM", data.IM)
IRM = sus.RigidBody("IRM", data.IRM)
MIR = sus.RigidBody("MIR", data.MIR)
RM = sus.RigidBody("RM", data.RM)

# %%
# With a higher verbosity level, the GAS filter initialization method
# prints the names of the attachment points at the ends of the filters' internal spring.

# %%
# Wire instances
# --------------
# A similar procedure is carried out for the wires, with the only
# difference of not requring names:
wire_MIR = sus.Wire(data.wire_MIR)
wire_RM = sus.Wire(data.wire_RM)
wire_IM = sus.Wire(data.wire_IM)
wire_IRM = sus.Wire(data.wire_IRM)
wire_BF = sus.Wire(data.wire_BF)
wire_F1 = sus.Wire(data.wire_F1)

# %%
# Names are not required because the software identifies the wires by the body they hold.


# %%
# Suspension assembly
# -------------------
# Then comes the assembly procedure, which establishes connections between the bodies with the wires
# by invoking the :meth:`connect` method:
SR2.connect(GND, "for_F1", F1, "for_GND", wire_F1)
SR2.connect(F1, "for_BF", BF, "for_F1", wire_BF)
SR2.connect(BF, "for_IM", IM, "for_BF", wire_IM)
SR2.connect(BF, "for_IRM", IRM, "for_BF", wire_IRM)
SR2.connect(IM, "for_MIR", MIR, "for_IM", wire_MIR)
SR2.connect(IM, "for_RM", RM, "for_IM", wire_RM)

# %%
# The first two arguments are, in this order, the upper body and the name
# of its attachment point to use. The following two arguments
# are the corresponding elements in the lower body, and the fourth argument is the
# wire to use. The connection tree with the root at the ground can be shown with:
GND.show()

# %%
# The final step in the assembly procedure is to update the suspension:
SR2.update()

# %%
# This process calculates the body and wire loads, the wire stiffnesses, etc.
# For the GAS filters, with a higher verbosity level it prints the spring and
# counterweight masses required
# to achive the transfer function saturation values given by the user.
#

# %%
# Assembly information
# --------------------
# The outcome of the update can be displayed in two tables. The loads are shown with:
info.show_info(SR2, "load")

# %%
# And information about the links can be printed with:
info.show_info(SR2, "links")


# %%
# Equilibrium positions
# ---------------------
# The suspension is now ready for the calculation of the equilibrium positions. In KAGRA-like
# suspensions, all the wires are vertical in equilibrium. This conditions makes the
# estimation of the equilibrium positions possible without having to solve equations.
# The following method uses rational numbers to calculate symbolically the stretching lengths of
# wires and springs, to estimate the equilibrium positions of bodies, and then to check whether
# they satisfy the vector equation :math:`\nabla E_p=0`:

# sphinx_gallery_start_ignore
# SR2.calculate_equilibrium_positions()
# # %%
# This method can take the keyword parameter ``decimal_places``, which defaults to the
# value printed in the output line
#
# .. code-block:: python
#
#     For this task: decimal_places = ...
#
# This parameter sets the precision with which the multiple-precision library,
# Mpmath, will calculate the results. However, depending on the complexity of
# the system, it may be necessary to reduce it. This is alright as long as it is
# not larger than, say, a fraction of a micrometer or so.
# sphinx_gallery_end_ignore

SR2.estimate_equilibrium_positions()
# %%
# In this case, the measure of success is that the :math:`L_{\infty}(\nabla E_p)=0` exactly, condition that
# implies that there is no need to solve the equation above. There is a method to solve the
# equation numerically with Mpmath for multiple precision aritmentic. However, it is
# computationally expensive and should be used only when the method above fails and cannot be
# easily fixed. Such a method is under review and will be described in a tutotial when ready.


# %%
# The values of the equlibrium positions can be printed with:
info.print_equilibrium_positions(SR2)
# %%
# This method may take a keyword parameter ``n_tables`` for the number of adjacent tables into which
# the results can be split when printed. In this example, the two columns have exactly the same values
# because the estimated values produced the best result and were copied into the final values column.

# %%
# Mass and stiffness matrices
# ---------------------------
# These matrices represent the linearization of the system around the
# equilibrum positions. The calculation of the mass matrix prints
# information that may be useful:
SR2.calculate_mass_matrix()

# %%
# Next, for the purposes of the later calculating the eigenvectors,
# it is suitable to calculate the stiffness matrix without
# structural damping by setting ``with_damping = False``:
SR2.calculate_stiffness_matrix(with_damping=False)


# %%
# As the output heading indicates, for calculating transfer functions
# it is necessary to set ``with_damping = True``.


# %%
# Frequencies and shapes of resonance modes
# -----------------------------------------
# Having calculated the mass and stiffness matrices, the eigenfrequencies and
# eigenvectors follow with:
SR2.calculate_eigenvectors()


# %%
# Then, the eigenvalues can be printed in table form:
info.print_eigenfreq(SR2, n_tables=4)

# %%
# Particular eigenvectors can also be shown:
n = 16
info.print_eigen(SR2, n)

# %%
# where ``n`` is the mode number from the list printed above.

# %%
# Animation
# ---------
# Rendering the animation requires first the preparation of the eigenvectors
# into a format convenient for VPython:
anime.prepare_anime(SR2)


# %%
# An interactive 3D animation is then generated with
anime.show_anime(SR2, n)

# %%
# where ``n`` is again the mode number from the list printed above:

# %%
# .. image:: ../_static/SR2_still_anime.png
#    :alt: Three-dimensional visualization of the mechanical system
#    :align: center
#    :width: 50%

# %%
# The figure in this tutorial is still, but a fully interactive
# 3D animation should open in a browser in your computer.
