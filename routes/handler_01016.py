from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01016', methods=['GET'])
	def Handler01016_get():
		return Handler01016_post()

	@app.route('/api/xss-00/Handler01016', methods=['POST'])
	def Handler01016_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf78259 = configparser.ConfigParser()
		conf78259.add_section('section78259')
		conf78259.set('section78259', 'keyA-78259', 'a-Value')
		conf78259.set('section78259', 'keyB-78259', param)
		bar = conf78259.get('section78259', 'keyB-78259')


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

