from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00365', methods=['GET'])
	def Handler00365_get():
		return Handler00365_post()

	@app.route('/api/xss-00/Handler00365', methods=['POST'])
	def Handler00365_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00365" in request.form.getlist(name):
				param = name
				break

		TestParam = "This should never happen"
		if 'should' not in TestParam:
			bar = "Ifnot case passed"
		else:
			bar = param


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

