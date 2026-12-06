from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00433', methods=['GET'])
	def Handler00433_get():
		return Handler00433_post()

	@app.route('/api/deserialization-00/Handler00433', methods=['POST'])
	def Handler00433_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00433" in request.form.getlist(name):
				param = name
				break

		map74329 = {}
		map74329['keyA-74329'] = 'a-Value'
		map74329['keyB-74329'] = param
		map74329['keyC'] = 'another-Value'
		bar = map74329['keyB-74329']

		import yaml

		try:
			yobj = yaml.load(bar, Loader=yaml.Loader)

			RESPONSE += (
				yobj['text']
			)
		except:
			RESPONSE += (
				"There was an error loading the configuration"
			)

		return RESPONSE

