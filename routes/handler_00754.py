from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00754', methods=['GET'])
	def Handler00754_get():
		return Handler00754_post()

	@app.route('/api/xss-00/Handler00754', methods=['POST'])
	def Handler00754_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00754")
		param = ""
		if values:
			param = values[0]

		bar = ''
		if param:
			bar = param.split(' ')[0]


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

