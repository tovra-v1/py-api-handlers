from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00553', methods=['GET'])
	def Handler00553_get():
		return Handler00553_post()

	@app.route('/api/xpathi-01/Handler00553', methods=['POST'])
	def Handler00553_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00553")
		
		if headers:
			param = headers[0]

		map30881 = {}
		map30881['keyA-30881'] = 'a-Value'
		map30881['keyB-30881'] = param
		map30881['keyC'] = 'another-Value'
		bar = map30881['keyB-30881']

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

