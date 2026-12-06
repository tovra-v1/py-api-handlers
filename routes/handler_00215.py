from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00215', methods=['GET'])
	def Handler00215_get():
		return Handler00215_post()

	@app.route('/api/xpathi-00/Handler00215', methods=['POST'])
	def Handler00215_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00215")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf11795 = configparser.ConfigParser()
		conf11795.add_section('section11795')
		conf11795.set('section11795', 'keyA-11795', 'a-Value')
		conf11795.set('section11795', 'keyB-11795', param)
		bar = conf11795.get('section11795', 'keyB-11795')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=$name]'
			nodes = root.xpath(query, name=bar)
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

