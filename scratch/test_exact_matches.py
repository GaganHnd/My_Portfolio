with open('framerusercontent.com/sites/4XPTsHoz529ZH0PtrkfzIR/shared-lib.Uvw1fx-h.mjs') as f:
    js = f.read()

# Entry 0
start0 = js.find('/*#__PURE__*/ p(`div`,{className:`framer-h0r0di`,"data-framer-name":`tl-c-0`')
end0 = js.find(']})]}),/*#__PURE__*/ p(X,{__framer__animate:{transition:lc}', start0) + 3 # including ]})

print("Entry 0:", js[start0:end0])

# Entry 1
start1 = js.find('/*#__PURE__*/ p(`div`,{className:`framer-9uq03i`,"data-framer-name":`tl-c-1`')
end1 = js.find(']})]}),/*#__PURE__*/ p(X,{__framer__animate:{transition:rc}', start1) + 3

print("\nEntry 1:", js[start1:end1])

# Entry 2
start2 = js.find('/*#__PURE__*/ p(`div`,{className:`framer-8mxdjo`,"data-framer-name":`tl-c-2`')
end2 = js.find(']})]})]})}),/*#__PURE__*/ m(v.section', start2) + 3

print("\nEntry 2:", js[start2:end2])
