from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00760', methods=['GET'])
	def Handler00760_get():
		return Handler00760_post()

	@app.route('/api/xpathi-01/Handler00760', methods=['POST'])
	def Handler00760_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00760")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf16459 = configparser.ConfigParser()
		conf16459.add_section('section16459')
		conf16459.set('section16459', 'keyA-16459', 'a-Value')
		conf16459.set('section16459', 'keyB-16459', param)
		bar = conf16459.get('section16459', 'keyB-16459')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=\'{bar}\']'
			nodes = root.xpath(query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

