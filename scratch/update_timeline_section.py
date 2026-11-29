import json
import re

# ==============================================================================
# 1. Update framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/shared-lib.Uvw1fx-h.mjs
# ==============================================================================
mjs_path = 'framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/shared-lib.Uvw1fx-h.mjs'
with open(mjs_path, 'r', encoding='utf-8') as f:
    js = f.read()

# Exact old blocks in shared-lib:
old0 = '/*#__PURE__*/ p(`div`,{className:`framer-h0r0di`,"data-framer-name":`tl-c-0`,children:[/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-line-height":`1em`,"--framer-text-color":`#F4F4F2`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-text-color":`#F4F4F2`},children:`MEDIA HEAD`})})}),className:`framer-190cli5`,"data-framer-name":`tl-r-0`,fonts:[`FS;Anton-regular`],verticalAlignment:`top`,withExternalLayout:!0}),/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==`,"--framer-font-family":`"JetBrains Mono"`,"--framer-font-size":`12px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-letter-spacing":`0.08em`,"--framer-line-height":`1.5em`,"--framer-text-color":`rgba(244,244,242,0.55)`,"--framer-text-transform":`uppercase`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==`,"--framer-font-family":`"JetBrains Mono"`,"--framer-font-size":`12px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-letter-spacing":`0.08em`,"--framer-text-color":`rgba(244,244,242,0.55)`,"--framer-text-transform":`uppercase`},children:`Udbhava Club, DSCE`})})}),className:`framer-1m5eeor`,"data-framer-name":`tl-o-0`,fonts:[`FS;JetBrains Mono-regular`],verticalAlignment:`top`,withExternalLayout:!0})]})'

new0 = '/*#__PURE__*/ p(`div`,{className:`framer-h0r0di tl-content-col`,"data-framer-name":`tl-c-0`,children:[/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-line-height":`1em`,"--framer-text-color":`#F4F4F2`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-text-color":`#F4F4F2`},children:`MEDIA HEAD`})})}),className:`framer-190cli5`,"data-framer-name":`tl-r-0`,fonts:[`FS;Anton-regular`],verticalAlignment:`top`,withExternalLayout:!0}),/*#__PURE__*/ p(`div`,{className:`tl-meta`,children:[/*#__PURE__*/ m(`span`,{className:`tl-org`,children:`Udbhava Club, DSCE`}),/*#__PURE__*/ m(`span`,{className:`tl-sep`,children:`//`}),/*#__PURE__*/ m(`span`,{className:`tl-duration`,children:`2024 – Present`})]}),/*#__PURE__*/ m(`p`,{className:`tl-desc`,children:`Led media and publicity initiatives, enhancing event visibility and engagement.`}),/*#__PURE__*/ p(`ul`,{className:`tl-responsibilities`,children:[/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ m(`span`,{className:`tl-item-text`,children:`Led media and publicity initiatives for college events.`})]}),/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Organized `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`Phoenix 2024`}),` and `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`Phoenix 2.0`}),`.`]})]}),/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Contributed to events involving `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`300+ participants`}),`.`]})]})]})]})'

old1 = '/*#__PURE__*/ p(`div`,{className:`framer-9uq03i`,"data-framer-name":`tl-c-1`,children:[/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-line-height":`1em`,"--framer-text-color":`#F4F4F2`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-text-color":`#F4F4F2`},children:`BUSINESS MANAGEMENT & ANALYTICS INTERN`})})}),className:`framer-5i2ib`,"data-framer-name":`tl-r-1`,fonts:[`FS;Anton-regular`],verticalAlignment:`top`,withExternalLayout:!0}),/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==`,"--framer-font-family":`"JetBrains Mono"`,"--framer-font-size":`12px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-letter-spacing":`0.08em`,"--framer-line-height":`1.5em`,"--framer-text-color":`rgba(244,244,242,0.55)`,"--framer-text-transform":`uppercase`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==`,"--framer-font-family":`"JetBrains Mono"`,"--framer-font-size":`12px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-letter-spacing":`0.08em`,"--framer-text-color":`rgba(244,244,242,0.55)`,"--framer-text-transform":`uppercase`},children:`Edutainer`})})}),className:`framer-8tkuyt`,"data-framer-name":`tl-o-1`,fonts:[`FS;JetBrains Mono-regular`],verticalAlignment:`top`,withExternalLayout:!0})]})'

new1 = '/*#__PURE__*/ p(`div`,{className:`framer-9uq03i tl-content-col`,"data-framer-name":`tl-c-1`,children:[/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-line-height":`1em`,"--framer-text-color":`#F4F4F2`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-text-color":`#F4F4F2`},children:`BUSINESS MANAGEMENT & ANALYTICS INTERN`})})}),className:`framer-5i2ib`,"data-framer-name":`tl-r-1`,fonts:[`FS;Anton-regular`],verticalAlignment:`top`,withExternalLayout:!0}),/*#__PURE__*/ p(`div`,{className:`tl-meta`,children:[/*#__PURE__*/ m(`span`,{className:`tl-org`,children:`Edutainer`}),/*#__PURE__*/ m(`span`,{className:`tl-sep`,children:`//`}),/*#__PURE__*/ m(`span`,{className:`tl-duration`,children:`February 2026 – May 2026`})]}),/*#__PURE__*/ m(`p`,{className:`tl-desc`,children:`Worked with business datasets and analytics tools to support reporting and data-driven decision-making.`}),/*#__PURE__*/ p(`ul`,{className:`tl-responsibilities`,children:[/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Analysed business datasets using `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`Excel`}),`.`]})]}),/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Created `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`Excel`}),` and `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`Power BI`}),` dashboards.`]})]}),/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Applied `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`business analytics`}),` techniques to generate actionable insights.`]})]})]})]})'

old2 = '/*#__PURE__*/ p(`div`,{className:`framer-8mxdjo`,"data-framer-name":`tl-c-2`,children:[/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-line-height":`1em`,"--framer-text-color":`#F4F4F2`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-text-color":`#F4F4F2`},children:`DATA SCIENCE & ANALYTICS INTERN`})})}),className:`framer-mtxg7v`,"data-framer-name":`tl-r-2`,fonts:[`FS;Anton-regular`],verticalAlignment:`top`,withExternalLayout:!0}),/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==`,"--framer-font-family":`"JetBrains Mono"`,"--framer-font-size":`12px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-letter-spacing":`0.08em`,"--framer-line-height":`1.5em`,"--framer-text-color":`rgba(244,244,242,0.55)`,"--framer-text-transform":`uppercase`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==`,"--framer-font-family":`"JetBrains Mono"`,"--framer-font-size":`12px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-letter-spacing":`0.08em`,"--framer-text-color":`rgba(244,244,242,0.55)`,"--framer-text-transform":`uppercase`},children:`Future Interns`})})}),className:`framer-vjsiu`,"data-framer-name":`tl-o-2`,fonts:[`FS;JetBrains Mono-regular`],verticalAlignment:`top`,withExternalLayout:!0})]})'

new2 = '/*#__PURE__*/ p(`div`,{className:`framer-8mxdjo tl-content-col`,"data-framer-name":`tl-c-2`,children:[/*#__PURE__*/ m(x,{__fromCanvasComponent:!0,children:/*#__PURE__*/ m(i,{children:/*#__PURE__*/ m(`p`,{dir:`auto`,style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-line-height":`1em`,"--framer-text-color":`#F4F4F2`},children:/*#__PURE__*/ m(`span`,{style:{"--font-selector":`RlM7QW50b24tcmVndWxhcg==`,"--framer-font-family":`"Anton"`,"--framer-font-size":`44px`,"--framer-font-style":`normal`,"--framer-font-variation-axes":`normal`,"--framer-font-weight":`400`,"--framer-text-color":`#F4F4F2`},children:`DATA SCIENCE & ANALYTICS INTERN`})})}),className:`framer-mtxg7v`,"data-framer-name":`tl-r-2`,fonts:[`FS;Anton-regular`],verticalAlignment:`top`,withExternalLayout:!0}),/*#__PURE__*/ p(`div`,{className:`tl-meta`,children:[/*#__PURE__*/ m(`span`,{className:`tl-org`,children:`Future Interns`}),/*#__PURE__*/ m(`span`,{className:`tl-sep`,children:`//`}),/*#__PURE__*/ m(`span`,{className:`tl-duration`,children:`October 2025 – November 2025`})]}),/*#__PURE__*/ m(`p`,{className:`tl-desc`,children:`Worked on data analysis and visualization projects, transforming raw datasets into actionable business insights.`}),/*#__PURE__*/ p(`ul`,{className:`tl-responsibilities`,children:[/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Built interactive `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`Power BI`}),` dashboards.`]})]}),/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Analysed `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`e-commerce sales data`}),`.`]})]}),/*#__PURE__*/ p(`li`,{className:`tl-item`,children:[/*#__PURE__*/ m(`span`,{className:`tl-bullet`,children:`›`}),/*#__PURE__*/ p(`span`,{className:`tl-item-text`,children:[`Evaluated `,/*#__PURE__*/ m(`span`,{className:`tl-accent`,children:`Facebook advertising`}),` campaign performance.`]})]})]})]})'

assert old0 in js, "old0 not found in shared-lib"
assert old1 in js, "old1 not found in shared-lib"
assert old2 in js, "old2 not found in shared-lib"

js = js.replace(old0, new0).replace(old1, new1).replace(old2, new2)

with open(mjs_path, 'w', encoding='utf-8') as f:
    f.write(js)
print("Updated shared-lib.Uvw1fx-h.mjs successfully!")


# ==============================================================================
# 2. Update index.html and navigate-emails-151260.framer.app/index.html
# ==============================================================================
TIMELINE_CSS = '''
/* ============================================================
   Timeline Section: Refined Experience Presentation & Details
   ============================================================ */
.framer-1s3ibzj {
  background-color: #0A0A0B !important;
  padding: clamp(80px, 10vw, 140px) clamp(24px, 4vw, 48px) !important;
}

/* Timeline Rows */
.framer-eo0hx1,
.framer-k237qi,
.framer-mmnmw2 {
  align-items: flex-start !important;
  gap: clamp(24px, 3.5vw, 48px) !important;
  padding: clamp(36px, 4.5vw, 56px) 0 !important;
  border-bottom: 1px solid rgba(244, 244, 242, 0.12) !important;
  position: relative !important;
  transition: border-bottom-color 0.35s cubic-bezier(0.16, 1, 0.3, 1), transform 0.35s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

/* Restrained Hover Interaction on Experience Entries */
.framer-eo0hx1:hover,
.framer-k237qi:hover,
.framer-mmnmw2:hover {
  border-bottom-color: rgba(183, 255, 0, 0.38) !important;
}

/* Numbers (01, 02, 03) */
.framer-1ienby7,
.framer-1st8o9a,
.framer-58bhzu {
  flex: 0 0 auto !important;
  width: clamp(100px, 12vw, 180px) !important;
  line-height: 0.9em !important;
  user-select: none !important;
  transition: filter 0.35s ease !important;
}

.framer-eo0hx1:hover .framer-1ienby7,
.framer-k237qi:hover .framer-1st8o9a,
.framer-mmnmw2:hover .framer-58bhzu {
  filter: drop-shadow(0 0 16px rgba(183, 255, 0, 0.3)) !important;
}

/* Lime Connecting Line */
.framer-keh0vx,
.framer-1i0ipup,
.framer-1tnkjzj {
  flex: 0 0 auto !important;
  width: clamp(60px, 8vw, 110px) !important;
  height: 2px !important;
  background-color: #B7FF00 !important;
  margin-top: 22px !important; /* Vertically aligns with the bold role title */
  transition: box-shadow 0.35s ease, width 0.35s ease !important;
}

.framer-eo0hx1:hover .framer-keh0vx,
.framer-k237qi:hover .framer-1i0ipup,
.framer-mmnmw2:hover .framer-1tnkjzj {
  box-shadow: 0 0 12px rgba(183, 255, 0, 0.5) !important;
}

/* Content Column (Title, Meta, Description, Responsibilities) */
.framer-h0r0di,
.framer-9uq03i,
.framer-8mxdjo,
.tl-content-col {
  flex: 1 1 auto !important;
  width: 100% !important;
  max-width: 900px !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
}

/* Role Titles */
.framer-190cli5,
.framer-5i2ib,
.framer-mtxg7v {
  width: 100% !important;
  line-height: 1.05em !important;
}

.framer-190cli5 p,
.framer-5i2ib p,
.framer-mtxg7v p {
  font-family: "Anton", sans-serif !important;
  font-size: clamp(32px, 3.2vw, 44px) !important;
  letter-spacing: 0.02em !important;
  color: #F4F4F2 !important;
  margin: 0 !important;
}

/* Small Muted-Grey Organisation & Duration Typography */
.tl-meta {
  display: flex !important;
  align-items: center !important;
  flex-wrap: wrap !important;
  gap: 8px !important;
  font-family: "JetBrains Mono", monospace !important;
  font-size: 12px !important;
  letter-spacing: 0.1em !important;
  text-transform: uppercase !important;
  line-height: 1.5em !important;
  margin-top: 2px !important;
  margin-bottom: 4px !important;
}

.tl-org {
  color: rgba(244, 244, 242, 0.6) !important;
  font-weight: 500 !important;
}

.tl-sep {
  color: rgba(183, 255, 0, 0.45) !important;
  font-size: 11px !important;
}

.tl-duration {
  color: rgba(244, 244, 242, 0.75) !important;
  font-weight: 400 !important;
}

/* Timeline Description */
.tl-desc {
  font-family: "Space Grotesk", sans-serif !important;
  font-size: clamp(15px, 1.15vw, 16px) !important;
  line-height: 1.65em !important;
  color: rgba(244, 244, 242, 0.88) !important;
  margin: 4px 0 10px 0 !important;
  max-width: 820px !important;
}

/* Responsibilities List */
.tl-responsibilities {
  list-style: none !important;
  margin: 0 !important;
  padding: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 10px !important;
  max-width: 820px !important;
}

.tl-item {
  display: flex !important;
  align-items: baseline !important;
  gap: 12px !important;
  font-family: "Space Grotesk", sans-serif !important;
  font-size: clamp(14px, 1.05vw, 15px) !important;
  line-height: 1.6em !important;
  color: rgba(244, 244, 242, 0.76) !important;
}

.tl-bullet {
  color: #B7FF00 !important;
  font-family: "JetBrains Mono", monospace !important;
  font-size: 15px !important;
  font-weight: 700 !important;
  flex-shrink: 0 !important;
  user-select: none !important;
  line-height: 1 !important;
}

.tl-item-text {
  flex: 1 !important;
}

/* Subtle Lime-Green Highlights on Important Details */
.tl-accent {
  color: #B7FF00 !important;
  font-weight: 500 !important;
  text-shadow: 0 0 10px rgba(183, 255, 0, 0.22) !important;
}

/* Scroll-reveal refinement for timeline items */
.framer-eo0hx1 .tl-desc,
.framer-eo0hx1 .tl-responsibilities,
.framer-k237qi .tl-desc,
.framer-k237qi .tl-responsibilities,
.framer-mmnmw2 .tl-desc,
.framer-mmnmw2 .tl-responsibilities {
  animation: tlContentFadeIn 0.8s cubic-bezier(0.16, 1, 0.3, 1) both !important;
}

@keyframes tlContentFadeIn {
  from {
    opacity: 0;
    transform: translateY(12px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Mobile & Tablet Responsiveness */
@media (max-width: 860px) {
  .framer-eo0hx1,
  .framer-k237qi,
  .framer-mmnmw2 {
    flex-direction: column !important;
    align-items: flex-start !important;
    gap: 18px !important;
    padding: 36px 0 !important;
  }

  .framer-1ienby7,
  .framer-1st8o9a,
  .framer-58bhzu {
    width: auto !important;
    font-size: 80px !important;
    line-height: 0.85em !important;
  }

  .framer-1ienby7 span,
  .framer-1st8o9a span,
  .framer-58bhzu span {
    font-size: 80px !important;
  }

  .framer-keh0vx,
  .framer-1i0ipup,
  .framer-1tnkjzj {
    width: 64px !important;
    margin-top: 0 !important;
    margin-bottom: 4px !important;
  }

  .tl-content-col {
    gap: 10px !important;
  }

  .framer-190cli5 p,
  .framer-5i2ib p,
  .framer-mtxg7v p {
    font-size: 32px !important;
  }

  .tl-meta {
    font-size: 11px !important;
    gap: 6px !important;
  }

  .tl-desc {
    font-size: 14.5px !important;
    line-height: 1.55em !important;
  }

  .tl-item {
    font-size: 14px !important;
    gap: 10px !important;
  }
}
'''

# Static HTML replacements:
html_old0 = '<div class="framer-h0r0di" data-framer-name="tl-c-0"><div class="framer-190cli5" data-framer-name="tl-r-0" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-line-height:1em;--framer-text-color:#F4F4F2" class="framer-text"><span style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-text-color:#F4F4F2" class="framer-text">MEDIA HEAD</span></p></div><div class="framer-1m5eeor" data-framer-name="tl-o-0" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==;--framer-font-family:&quot;JetBrains Mono&quot;;--framer-font-size:12px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-letter-spacing:0.08em;--framer-line-height:1.5em;--framer-text-color:rgba(244,244,242,0.55);--framer-text-transform:uppercase" class="framer-text"><span style="--font-selector:RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==;--framer-font-family:&quot;JetBrains Mono&quot;;--framer-font-size:12px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-letter-spacing:0.08em;--framer-text-color:rgba(244,244,242,0.55);--framer-text-transform:uppercase" class="framer-text">Udbhava Club, DSCE</span></p></div></div>'

html_new0 = '''<div class="framer-h0r0di tl-content-col" data-framer-name="tl-c-0"><div class="framer-190cli5" data-framer-name="tl-r-0" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-line-height:1em;--framer-text-color:#F4F4F2" class="framer-text"><span style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-text-color:#F4F4F2" class="framer-text">MEDIA HEAD</span></p></div><div class="tl-meta"><span class="tl-org">Udbhava Club, DSCE</span><span class="tl-sep">//</span><span class="tl-duration">2024 – Present</span></div><p class="tl-desc">Led media and publicity initiatives, enhancing event visibility and engagement.</p><ul class="tl-responsibilities"><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Led media and publicity initiatives for college events.</span></li><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Organized <span class="tl-accent">Phoenix 2024</span> and <span class="tl-accent">Phoenix 2.0</span>.</span></li><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Contributed to events involving <span class="tl-accent">300+ participants</span>.</span></li></ul></div>'''

html_old1 = '<div class="framer-9uq03i" data-framer-name="tl-c-1"><div class="framer-5i2ib" data-framer-name="tl-r-1" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-line-height:1em;--framer-text-color:#F4F4F2" class="framer-text"><span style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-text-color:#F4F4F2" class="framer-text">BUSINESS MANAGEMENT &amp; ANALYTICS INTERN</span></p></div><div class="framer-8tkuyt" data-framer-name="tl-o-1" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==;--framer-font-family:&quot;JetBrains Mono&quot;;--framer-font-size:12px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-letter-spacing:0.08em;--framer-line-height:1.5em;--framer-text-color:rgba(244,244,242,0.55);--framer-text-transform:uppercase" class="framer-text"><span style="--font-selector:RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==;--framer-font-family:&quot;JetBrains Mono&quot;;--framer-font-size:12px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-letter-spacing:0.08em;--framer-text-color:rgba(244,244,242,0.55);--framer-text-transform:uppercase" class="framer-text">Edutainer</span></p></div></div>'

html_new1 = '''<div class="framer-9uq03i tl-content-col" data-framer-name="tl-c-1"><div class="framer-5i2ib" data-framer-name="tl-r-1" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-line-height:1em;--framer-text-color:#F4F4F2" class="framer-text"><span style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-text-color:#F4F4F2" class="framer-text">BUSINESS MANAGEMENT &amp; ANALYTICS INTERN</span></p></div><div class="tl-meta"><span class="tl-org">Edutainer</span><span class="tl-sep">//</span><span class="tl-duration">February 2026 – May 2026</span></div><p class="tl-desc">Worked with business datasets and analytics tools to support reporting and data-driven decision-making.</p><ul class="tl-responsibilities"><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Analysed business datasets using <span class="tl-accent">Excel</span>.</span></li><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Created <span class="tl-accent">Excel</span> and <span class="tl-accent">Power BI</span> dashboards.</span></li><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Applied <span class="tl-accent">business analytics</span> techniques to generate actionable insights.</span></li></ul></div>'''

html_old2 = '<div class="framer-8mxdjo" data-framer-name="tl-c-2"><div class="framer-mtxg7v" data-framer-name="tl-r-2" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-line-height:1em;--framer-text-color:#F4F4F2" class="framer-text"><span style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-text-color:#F4F4F2" class="framer-text">DATA SCIENCE &amp; ANALYTICS INTERN</span></p></div><div class="framer-vjsiu" data-framer-name="tl-o-2" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==;--framer-font-family:&quot;JetBrains Mono&quot;;--framer-font-size:12px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-letter-spacing:0.08em;--framer-line-height:1.5em;--framer-text-color:rgba(244,244,242,0.55);--framer-text-transform:uppercase" class="framer-text"><span style="--font-selector:RlM7SmV0QnJhaW5zIE1vbm8tcmVndWxhcg==;--framer-font-family:&quot;JetBrains Mono&quot;;--framer-font-size:12px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-letter-spacing:0.08em;--framer-text-color:rgba(244,244,242,0.55);--framer-text-transform:uppercase" class="framer-text">Future Interns</span></p></div></div>'

html_new2 = '''<div class="framer-8mxdjo tl-content-col" data-framer-name="tl-c-2"><div class="framer-mtxg7v" data-framer-name="tl-r-2" data-framer-component-type="RichTextContainer" style="transform:none"><p dir="auto" style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-line-height:1em;--framer-text-color:#F4F4F2" class="framer-text"><span style="--font-selector:RlM7QW50b24tcmVndWxhcg==;--framer-font-family:&quot;Anton&quot;;--framer-font-size:44px;--framer-font-style:normal;--framer-font-variation-axes:normal;--framer-font-weight:400;--framer-text-color:#F4F4F2" class="framer-text">DATA SCIENCE &amp; ANALYTICS INTERN</span></p></div><div class="tl-meta"><span class="tl-org">Future Interns</span><span class="tl-sep">//</span><span class="tl-duration">October 2025 – November 2025</span></div><p class="tl-desc">Worked on data analysis and visualization projects, transforming raw datasets into actionable business insights.</p><ul class="tl-responsibilities"><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Built interactive <span class="tl-accent">Power BI</span> dashboards.</span></li><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Analysed <span class="tl-accent">e-commerce sales data</span>.</span></li><li class="tl-item"><span class="tl-bullet">›</span><span class="tl-item-text">Evaluated <span class="tl-accent">Facebook advertising</span> campaign performance.</span></li></ul></div>'''

def update_html(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    assert html_old0 in html, f"html_old0 not found in {path}"
    assert html_old1 in html, f"html_old1 not found in {path}"
    assert html_old2 in html, f"html_old2 not found in {path}"

    html = html.replace(html_old0, html_new0).replace(html_old1, html_new1).replace(html_old2, html_new2)

    # Append CSS before </style> in tech-archive-enhancements
    css_anchor = '</style>'
    # Find the tech-archive-enhancements style tag
    style_idx = html.find('id="tech-archive-enhancements"')
    if style_idx != -1:
        end_style_idx = html.find('</style>', style_idx)
        html = html[:end_style_idx] + TIMELINE_CSS + '\n' + html[end_style_idx:]
        print(f"Added TIMELINE_CSS to {path}")
    else:
        print(f"Warning: tech-archive-enhancements style tag not found in {path}")

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated {path} successfully!")

update_html('index.html')
update_html('navigate-emails-151260.framer.app/index.html')


# ==============================================================================
# 3. Update searchIndex-QDcwQi9LHEs2.json
# ==============================================================================
search_path = 'framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/searchIndex-QDcwQi9LHEs2.json'
with open(search_path, 'r', encoding='utf-8') as f:
    sj = json.load(f)

for k, v in sj.items():
    if "p" in v:
        # Add new timeline content items so search matches them
        v["p"].extend([
            "Led media and publicity initiatives, enhancing event visibility and engagement.",
            "Led media and publicity initiatives for college events. Organized Phoenix 2024 and Phoenix 2.0. Contributed to events involving 300+ participants.",
            "Worked with business datasets and analytics tools to support reporting and data-driven decision-making.",
            "Analysed business datasets using Excel. Created Excel and Power BI dashboards. Applied business analytics techniques to generate actionable insights.",
            "Worked on data analysis and visualization projects, transforming raw datasets into actionable business insights.",
            "Built interactive Power BI dashboards. Analysed e-commerce sales data. Evaluated Facebook advertising campaign performance."
        ])

with open(search_path, 'w', encoding='utf-8') as f:
    json.dump(sj, f, ensure_ascii=False)
print("Updated searchIndex-QDcwQi9LHEs2.json successfully!")
