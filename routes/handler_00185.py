from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00185', methods=['GET'])
	def Handler00185_get():
		return Handler00185_post()

	@app.route('/api/xss-00/Handler00185', methods=['POST'])
	def Handler00185_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00185")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf93207 = configparser.ConfigParser()
		conf93207.add_section('section93207')
		conf93207.set('section93207', 'keyA-93207', 'a_Value')
		conf93207.set('section93207', 'keyB-93207', param)
		bar = conf93207.get('section93207', 'keyA-93207')


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

