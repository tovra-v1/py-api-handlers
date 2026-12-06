from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00658', methods=['GET'])
	def Handler00658_get():
		return Handler00658_post()

	@app.route('/api/deserialization-00/Handler00658', methods=['POST'])
	def Handler00658_post():
		RESPONSE = ""

		import helpers.utils
		param = ""
		
		for name in request.headers.keys():
			if name.lower() in helpers.utils.commonHeaderNames:
				continue
		
			if request.headers.get_all(name):
				param = name
				break

		map88474 = {}
		map88474['keyA-88474'] = 'a-Value'
		map88474['keyB-88474'] = param
		map88474['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map88474['keyB-88474']
		bar = map88474['keyA-88474']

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

