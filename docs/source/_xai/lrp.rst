Layer-Wise Relevance Propagation for Transformers
=================================================

A model prediction tells us what output the model produced, but not how its
computation attributed that output to the input. Layer-Wise Relevance
Propagation (LRP) traces a selected output backwards through the model and
assigns relevance to earlier layers and input features.

What Does LRP Explain?
----------------------

LRP explains a specific model output for a specific input. In classification,
the target is typically one class logit: the raw score before the final
softmax converts logits into probabilities. The explanation describes how the
model's computation attributes that score to the input features.

LRP is useful when we want to inspect which parts of an input support or oppose
a prediction. A gradient answers a related but different question: how
sensitive is the output to a small change in an input value? LRP instead
redistributes the output score already produced for the input.

Relevance is assigned according to the propagation rules used at each
operation. Positive relevance generally supports the selected output score;
negative relevance generally counts against it. These scores describe the
model's computation. They do not prove that a feature caused an outcome in the
real world.

Layer-Wise Relevance Propagation
--------------------------------

LRP starts with relevance at the selected output and propagates it backwards,
one layer at a time. At each step, a relevance rule distributes the relevance
of a layer's outputs among its inputs. For a layer with input units :math:`i`
and output units :math:`j`, the rule maps relevance :math:`R_j^{(l+1)}` to
relevance :math:`R_i^{(l)}`.

The aim is for the relevance assigned to a layer's inputs to account for the
relevance received by its outputs:

.. math::

   \sum_i R_i^{(l)} \approx \sum_j R_j^{(l+1)}.

This is called relevance conservation. Some rules preserve the total exactly
under their assumptions. Stabilizers and bias handling can absorb or
redistribute some relevance, so conservation may be approximate.

The :math:`\epsilon`-rule for linear layers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For a linear layer, let :math:`a_i` be the activation of unit :math:`i`, and
:math:`w_{ij}` the weight connecting unit :math:`i` in layer
:math:`l` to unit :math:`j` in layer :math:`l+1`. The weighted input to
unit :math:`j` is

.. math::

   z_j = \sum_{i'} a_{i'} w_{i'j}.

A common LRP rule for a linear layer is the :math:`\epsilon`-rule.

Formula:

.. math::

   R_i^{(l)} = \sum_j
   \frac{a_i w_{ij}}
        {\sum_{i'} a_{i'} w_{i'j} + \epsilon \cdot \operatorname{sign}(z_j)}
   \cdot R_j^{(l+1)}.

Notation: :math:`a_i` is the activation in layer :math:`l`; :math:`w_{ij}`
is the weight from unit :math:`i` to unit :math:`j`; :math:`z_j` is the
weighted input defined above; and :math:`\epsilon` is a small positive
stabilizer. The stabilizer prevents division by a denominator close to zero.
This rule is designed for linear operations; it should not be applied unchanged
to every operation in a neural network.

Moving backwards through a network
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The model is first evaluated in the normal forward direction. To explain a
classification, relevance is initialized at the selected class logit
:math:`z_c`, before softmax. The explanation then follows the model's
computation in reverse, using a rule suited to each operation.

Linear layers use a linear-layer rule such as the :math:`\epsilon`-rule.
Element-wise activations can use an identity rule that passes relevance to
their single input. At a residual addition, relevance is propagated into both
the skip path and the sublayer path; the two branches are not assumed to
receive equal shares.

For text, token IDs are discrete indices, not continuous values on which
relevance is computed. Relevance can instead be propagated to the token
embedding vectors. Summing the feature relevances within each token gives one
token-level score:

.. math::

   R_{\text{token }t} = \sum_d R_{t,d}.

From LRP to AttnLRP
-------------------

For transformers, this backward path passes through self-attention. Attention
combines nonlinear normalization with products of input-dependent quantities,
so the usual rules for linear layers are not sufficient. Attention-aware LRP
(AttnLRP) provides rules for these operations.

.. figure:: ../_figures/attnlrp_overview.svg
   :name: fig-attnlrp-overview
   :width: 100%
   :align: center
   :alt: Overview of AttnLRP. Forward pass through embeddings, transformer encoder and classifier, and the backward relevance pass in seven steps from the target class logit to per-token relevance.

   Tracing a transformer prediction back to its input tokens with AttnLRP. The
   upper part shows the forward computation; the lower panels show the backward
   relevance rule applied at each stage, numbered in the order of the figure's
   badges.

Self-attention is not one linear operation. It uses projections, a scaled
query-key product, softmax normalization, and a weighted sum of values. For one
attention head:

.. math::

   Q = HW_Q, \qquad K = HW_K, \qquad V = HW_V,

.. math::

   S = \operatorname{softmax}\frac{QK^\top}{\sqrt{d_k}}, \qquad
   A = (S), \qquad
   H' = AV.

Here :math:`H` is the input hidden state; :math:`Q`, :math:`K`, and
:math:`V` are query, key, and value projections; :math:`S` contains
query-key scores; :math:`A` contains normalized attention weights; and
:math:`H'` is the attention output.

Why attention needs its own rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The :math:`\epsilon`-rule describes relevance propagation through a linear
operation. Two parts of attention need different treatment:

* Softmax is nonlinear and couples positions. Each attention weight is
  normalized together with the other weights in its row. Changing one score
  can therefore change several attention weights.
* Matrix multiplication is bilinear. In :math:`H'=AV`, an output depends on
  both an attention weight and a value. In :math:`QK^\top`, each score
  depends jointly on a query and a key. Neither operation is a linear layer
  with fixed weights.

Applying the linear-layer rule directly to these operations would not represent
how their inputs jointly produce the output. AttnLRP therefore derives
operation-specific rules for softmax and bilinear products. These rules allow
relevance to pass through the attention computation instead of treating the
attention matrix as the explanation.

Rules for the attention operations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Softmax rule
^^^^^^^^^^^^

For one query position :math:`q`, let :math:`S_{qk}` be the score for key
position :math:`k`, and :math:`A_{qk}` its softmax output. AttnLRP uses the
following Taylor-based rule to propagate relevance from the attention weights
back to the scores:

.. math::

   R_{S_{qk}}
   =
   S_{qk}
   \left(
      R_{A_{qk}}
      -
      A_{qk}\sum_{k'} R_{A_{qk'}}
   \right).

The sum over :math:`k'` accounts for the fact that softmax outputs in one row
are coupled by normalization. The linearized softmax can absorb part of the
relevance, so exact conservation is not guaranteed at every softmax step.

Bilinear product rule
^^^^^^^^^^^^^^^^^^^^^

The matrix products in attention contain element-wise products. For a product
:math:`y=uv`, the uniform product rule assigns equal relevance to its two
factors:

.. math::

   R_u = \frac{1}{2}R_y, \qquad
   R_v = \frac{1}{2}R_y.

A matrix multiplication also sums many such products. Its complete relevance
rule accounts for both the products and the sum over positions; it is not
simply an equal split of all output relevance between the entire
:math:`A` and :math:`V` matrices. The same bilinear reasoning applies to
:math:`QK^\top`, where each score depends on both :math:`Q` and
:math:`K`.

Tracing relevance through an attention head
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Starting from relevance at the attention output :math:`H'`, AttnLRP proceeds
backwards through the operations:

#. The matrix-multiplication rule redistributes relevance through
   :math:`H'=AV` to the attention weights :math:`A` and value vectors
   :math:`V`.
#. The softmax rule propagates relevance from :math:`A` to the scores
   :math:`S`.
#. The bilinear rule propagates relevance from :math:`S` through
   :math:`QK^\top` to both queries :math:`Q` and keys :math:`K`.
#. The linear-layer rule propagates relevance through the :math:`Q`,
   :math:`K`, and :math:`V` projections to the input hidden states
   :math:`H`.

The query, key, and value paths therefore all contribute to relevance at the
attention input. Relevance then continues through earlier transformer layers
and, ultimately, to the input embeddings.

Interactive walkthrough
-----------------------

The walkthrough below steps through the backward pass for a small sentiment
example. Selecting a block in the diagram, or using the step buttons, shows the
relevance rule applied there, its inputs and outputs, and how relevance is
distributed. The numbers are illustrative.

.. raw:: html

   <iframe id="attnlrp-walkthrough"
           src="../_static/attnlrp_interactive.html?embed"
           title="Interactive walkthrough of the AttnLRP backward pass"
           width="100%" height="1500" loading="lazy"
           style="border: 0;"></iframe>
   <script>
   window.addEventListener("message", function (e) {
     var f = document.getElementById("attnlrp-walkthrough");
     if (f && e.source === f.contentWindow && e.data && e.data.attnlrp) {
       f.style.height = e.data.attnlrp + "px";
     }
   });
   </script>

The walkthrough is only available in the HTML version of this page.

Interpreting the resulting scores
---------------------------------

The final token scores summarize how the selected class logit is attributed
across the input under the chosen relevance rules. They depend on those rules
and on the model's computations. They are not causal effects, and they should
not be interpreted as probabilities.

Attention weights alone are not a complete explanation of a prediction. They
describe normalized routing weights in one attention head. The head's output
also depends on its value vectors, while the class logit depends on subsequent
layers and the classifier. AttnLRP traces relevance through these operations
to connect the selected output to the input.

References
----------

* Bach, S. et al. (2015). On Pixel-Wise Explanations for Non-Linear Classifier
  Decisions by Layer-Wise Relevance Propagation:
  https://doi.org/10.1371/journal.pone.0130140
* Achtibat, R. et al. (2024). AttnLRP: Attention-Aware Layer-Wise Relevance
  Propagation for Transformers:
  https://proceedings.mlr.press/v235/achtibat24a.html

