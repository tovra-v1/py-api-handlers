from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00686', methods=['GET'])
	def Handler00686_get():
		return Handler00686_post()

	@app.route('/api/xpathi-01/Handler00686', methods=['POST'])
	def Handler00686_post():
		RESPONSE = ""

		param = request.args.get("Handler00686")
		if not param:
			param = ""

		map98877 = {}
		map98877['keyA-98877'] = 'a-Value'
		map98877['keyB-98877'] = param
		map98877['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map98877['keyB-98877']
		bar = map98877['keyA-98877']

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

