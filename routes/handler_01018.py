from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01018', methods=['GET'])
	def Handler01018_get():
		return Handler01018_post()

	@app.route('/api/xss-00/Handler01018', methods=['POST'])
	def Handler01018_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		superstring = f'85812{param}abcd'
		bar = superstring[len('85812'):len(superstring)-5]


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

