.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1186 demo
grafico:
	./bin/ara1186 grafico assets/grafico.svg
serve:
	./bin/ara1186 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1186 grafico /tmp/ara1186-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1186-grafico-check.svg
	./bin/ara1186 demo > /dev/null
	./bin/ara1186 analyze exemplo/dados.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {{}} +
