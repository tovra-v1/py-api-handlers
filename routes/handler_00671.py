from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00671', methods=['GET'])
	def Handler00671_get():
		return Handler00671_post()

	@app.route('/api/xss-00/Handler00671', methods=['POST'])
	def Handler00671_post():
		RESPONSE = ""

		param = request.args.get("Handler00671")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf39424 = configparser.ConfigParser()
		conf39424.add_section('section39424')
		conf39424.set('section39424', 'keyA-39424', 'a_Value')
		conf39424.set('section39424', 'keyB-39424', param)
		bar = conf39424.get('section39424', 'keyA-39424')


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

