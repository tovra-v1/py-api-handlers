from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler01100', methods=['GET'])
	def Handler01100_get():
		return Handler01100_post()

	@app.route('/api/deserialization-00/Handler01100', methods=['POST'])
	def Handler01100_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf30057 = configparser.ConfigParser()
		conf30057.add_section('section30057')
		conf30057.set('section30057', 'keyA-30057', 'a_Value')
		conf30057.set('section30057', 'keyB-30057', param)
		bar = conf30057.get('section30057', 'keyA-30057')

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

