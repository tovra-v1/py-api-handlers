from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00188', methods=['GET'])
	def Handler00188_get():
		return Handler00188_post()

	@app.route('/api/xss-00/Handler00188', methods=['POST'])
	def Handler00188_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00188")
		param = ""
		if values:
			param = values[0]

		superstring = f'20259{param}abcd'
		bar = superstring[len('20259'):len(superstring)-5]


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

