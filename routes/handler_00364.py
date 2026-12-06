from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00364', methods=['GET'])
	def Handler00364_get():
		return Handler00364_post()

	@app.route('/api/xss-00/Handler00364', methods=['POST'])
	def Handler00364_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00364" in request.form.getlist(name):
				param = name
				break

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

