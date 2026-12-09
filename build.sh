pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex > build/main_1.log 2>&1 && \
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex > build/main_2.log 2>&1
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build supplemental.tex > build/supplemental_1.log 2>&1 && \
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build supplemental.tex > build/supplemental_2.log 2>&1
