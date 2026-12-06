from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00514', methods=['GET'])
	def Handler00514_get():
		return Handler00514_post()

	@app.route('/api/deserialization-00/Handler00514', methods=['POST'])
	def Handler00514_post():
		RESPONSE = ""

		param = request.headers.get("Handler00514")
		if not param:
		    param = ""

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import yaml

		try:
			yobj = yaml.safe_load(bar)

			RESPONSE += (
				yobj['text']
			)
		except:
			RESPONSE += (
				"There was an error loading the configuration"
			)

		return RESPONSE

